# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L75765) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2304) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70523) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71874) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_olive.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71975) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| tPNG | [Help](../../docs/core_catalog/bindings/graphics_tpng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_tpng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L81937) | Decode a PNG byte buffer into allocated RGBA pixels with explicit width and height outputs. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67461) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73604) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-colors"></a>
## Colors, palettes and pixel formats

The pixel format determines channel order and pixel size. A palette maps an index to a color; format conversion transforms the channel values themselves. RGBA8, for example, contains four eight-bit channels per pixel.

The same red color in two representations: RGBA8 bytes and four normalized float components.

```lmx
Red:
    [4]u8: bytes := [255 0 0 255]
    [4]float: normalized := [1.0 0.0 0.0 1.0]
```

<a id="family-colors-palette"></a>
### Palettes and color indices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `palette`, `surface`, `img`, `info` | Palette, associated surface or color-mode description. |
| `colors`, `firstcolor`, `ncolors` | Color array, first modified index and number of colors to write. |
| `r`, `g`, `b`, `a` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |

- [`image\CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L73870)

  Create a palette structure with the specified number of color entries.

  **Result:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  there wasn't enough memory); call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L73870):**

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

  Source: [SDL_pixels.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1246) · [LMX adapter: image.lm2:73862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73862) · [SDL_pixels.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1264) · [LMX adapter: image.lm2:73862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dda4db35d658cee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreatePalette](https://wiki.libsdl.org/SDL3/SDL_CreatePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75083)

  Create a palette and associate it with a surface.

  **Result:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  the surface didn't have an index format); call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75083):**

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

  Source: [SDL_surface.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-309) · [LMX adapter: image.lm2:75075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75075) · [SDL_surface.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-338) · [LMX adapter: image.lm2:75075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d04bb859fa5eb67b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_CreateSurfacePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L74993)

  Free a palette created with SDL_CreatePalette().

  **Call shape [`SDL_DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L74993):**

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

  Source: [SDL_pixels.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1283) · [LMX adapter: image.lm2:74988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74988) · [SDL_pixels.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1295) · [LMX adapter: image.lm2:74988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74988)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4959884ef39a8f6f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyPalette](https://wiki.libsdl.org/SDL3/SDL_DestroyPalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75090)

  Get the palette used by a surface.

  **Result:** a pointer to the palette used by the surface, or NULL if there is
  no palette used.

  **Call shape [`SDL_GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75090):**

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

  Source: [SDL_surface.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-363) · [LMX adapter: image.lm2:75075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75075) · [SDL_surface.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-376) · [LMX adapter: image.lm2:75075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b04dc56627df119).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_GetSurfacePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L74113)

  Set a range of colors in a palette.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L74113):**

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

  Source: [SDL_pixels.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1266) · [LMX adapter: image.lm2:74101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74101) · [SDL_pixels.h:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1281) · [LMX adapter: image.lm2:74101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc593b0ce3b0ddad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPaletteColors](https://wiki.libsdl.org/SDL3/SDL_SetPaletteColors) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L74504)

  Set the palette used by a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L74504):**

  ```lm2
  image\sdl\SetSurfacePalette(input_surface input_palette)
  ```

  <a id="worked-capi_eaf1c6c6cb2a0346"></a>
  **LMX example · `SDL_SetSurfacePalette`**

  Record the answer from `SetSurfacePalette` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\sdl\SetSurfacePalette(surface palette)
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

  Source: [SDL_surface.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-340) · [LMX adapter: image.lm2:74495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74495) · [SDL_surface.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-361) · [LMX adapter: image.lm2:74495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf1c6c6cb2a0346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_SetSurfacePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2538)

  converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

  **Call shape [`cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2538):**

  ```lm2
  image\cute_png\cp_depallete_indexed_image(input_img)
  ```

  **Implementation in header:** [cute_png.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1551) · [LMX adapter: image.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2532)

  Source: [cute_png.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-185) · [LMX adapter: image.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2532) · [cute_png.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-187) · [LMX adapter: image.lm2:2532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2532)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_97f6352b0124b7f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L71524)

  only returns true if there is a palette and there is a value in the palette with alpha < 255. Loops through the palette to check this.

  **Call shape [`lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L71524):**

  ```lm2
  image\lodepng\lodepng_has_palette_alpha(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3071)

  Source: [lodepng.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-450) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-452) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_6e0d2b2b7b32df77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:452 (lodepng: lodepng_has_palette_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-452) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L71542)

  has it got a palette? (only colortype 3)

  **Call shape [`lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L71542):**

  ```lm2
  image\lodepng\lodepng_is_palette_type(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3067)

  Source: [lodepng.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-448) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-449) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e83b982bac299758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:449 (lodepng: lodepng_is_palette_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-449) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L70844)

  add 1 color to the palette

  **Call shape [`lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L70844):**

  ```lm2
  image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3033)

  Source: [lodepng.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-435) · [LMX adapter: image.lm2:70833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70833) · [lodepng.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-436) · [LMX adapter: image.lm2:70833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70833)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_88412c455afefd04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:436 (lodepng: lodepng_palette_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-436) · [LMX adapter: image.lm2:70833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70833)

- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L71389)

  **Call shape [`lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L71389):**

  ```lm2
  image\lodepng\lodepng_palette_clear(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3027)

  Source: [lodepng.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374) · [lodepng.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ac0d0dc6a5142870).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:434 (lodepng: lodepng_palette_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374)

<a id="family-colors-layout"></a>
### Channels and pixel formats

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Channel bit masks and bits per pixel, describing component positions in a packed value. |
| `info`, `color`, `source`, `dest` | Color-mode description; source/dest select the source and destination descriptions when copying. |
| `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |

- [`image\GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L73889)

  Convert one of the enumerated pixel formats to a bpp value and RGBA masks.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L73889):**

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

  Source: [SDL_pixels.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1187) · [LMX adapter: image.lm2:73875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73875) · [SDL_pixels.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1205) · [LMX adapter: image.lm2:73875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73875)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26c17346633e4a81).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMasksForPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetMasksForPixelFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L73747)

  Create an SDL_PixelFormatDetails structure corresponding to a pixel format.

  **Result:** a pointer to a SDL_PixelFormatDetails structure or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L73747):**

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

  Source: [SDL_pixels.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1229) · [LMX adapter: image.lm2:73739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73739) · [SDL_pixels.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1244) · [LMX adapter: image.lm2:73739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e495d56dd825924f).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPixelFormatDetails](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatDetails) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L73944)

  Convert a bpp value and RGBA masks to an enumerated pixel format.

  **Result:** the SDL_PixelFormat value corresponding to the format masks, or
  SDL_PIXELFORMAT_UNKNOWN if there isn't a match.

  **Call shape [`SDL_GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L73944):**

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

  Source: [SDL_pixels.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1207) · [LMX adapter: image.lm2:73931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73931) · [SDL_pixels.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1227) · [LMX adapter: image.lm2:73931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73931)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a43aebb44abde1e0).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPixelFormatForMasks](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatForMasks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L73735)

  Get the human readable name of a pixel format.

  **Result:** the human readable name of the specified pixel format or
  "SDL_PIXELFORMAT_UNKNOWN" if the format isn't recognized.

  **Call shape [`SDL_GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L73735):**

  ```lm2
  image\sdl\GetPixelFormatName(input_format)
  ```

  <a id="worked-capi_008137ac04619b58"></a>
  **LMX example · `SDL_GetPixelFormatName`**

  An image has three bytes per pixel in red, green, blue order. Look up the SDL format name by code.

  ```lm2
  PixelLabel:
      return: const: @char
      run:
          image\sdl\SDL_PixelFormat: format := 0x17101803
          return: image\sdl\GetPixelFormatName(format)
  ```

  The result is SDL_PIXELFORMAT_RGB24. This format has no alpha channel.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_pixels.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-152)

  Source: [SDL_pixels.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1174) · [LMX adapter: image.lm2:73727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73727) · [SDL_pixels.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1185) · [LMX adapter: image.lm2:73727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73727)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_008137ac04619b58).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPixelFormatName](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L71378)

  **Call shape [`lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L71378):**

  ```lm2
  image\lodepng\lodepng_color_mode_cleanup(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2979)

  Source: [lodepng.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374) · [lodepng.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_fc57ef08b0f98dba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:428 (lodepng: lodepng_color_mode_cleanup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374)

- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L70828)

  return value is error code (0 means no error)

  **Call shape [`lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L70828):**

  ```lm2
  image\lodepng\lodepng_color_mode_copy(input_dest input_source)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2983)

  Source: [lodepng.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-429) · [LMX adapter: image.lm2:70820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70820) · [lodepng.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-430) · [LMX adapter: image.lm2:70820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70820)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_18d4416629671d8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:430 (lodepng: lodepng_color_mode_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-430) · [LMX adapter: image.lm2:70820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70820)

- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L71384)

  init, cleanup and copy functions to use with this struct

  **Call shape [`lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L71384):**

  ```lm2
  image\lodepng\lodepng_color_mode_init(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2952)

  Source: [lodepng.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-426) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374) · [lodepng.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-427) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_55414170957336cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:427 (lodepng: lodepng_color_mode_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-427) · [LMX adapter: image.lm2:71374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71374)

- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L70701)

  Makes a temporary LodePNGColorMode that does not need cleanup (no palette)

  **Call shape [`lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L70701):**

  ```lm2
  image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2994)

  Source: [lodepng.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-431) · [LMX adapter: image.lm2:70693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70693) · [lodepng.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-432) · [LMX adapter: image.lm2:70693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70693)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e327dbdff60bc235).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:432 (lodepng: lodepng_color_mode_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-432) · [LMX adapter: image.lm2:70693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70693)

- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L71510)

  get the total amount of bits per pixel, based on colortype and bitdepth in the struct

  **Call shape [`lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L71510):**

  ```lm2
  image\lodepng\lodepng_get_bpp(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3051)

  Source: [lodepng.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-439) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-440) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_40c443e47b01356f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:440 (lodepng: lodepng_get_bpp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-440) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L71517)

  get the amount of color channels used, based on colortype in the struct. If a palette is used, it counts as 1 channel.

  **Call shape [`lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L71517):**

  ```lm2
  image\lodepng\lodepng_get_channels(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3055)

  Source: [lodepng.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-441) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-443) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_37cb345e892fbf98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:443 (lodepng: lodepng_get_channels)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-443) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L71369)

  Returns the byte size of a raw image buffer with given width, height and color mode

  **Call shape [`lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L71369):**

  ```lm2
  image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3091)

  Source: [lodepng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-461) · [LMX adapter: image.lm2:71360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71360) · [lodepng.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-462) · [LMX adapter: image.lm2:71360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71360)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0038fb10a1c85897).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:462 (lodepng: lodepng_get_raw_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-462) · [LMX adapter: image.lm2:71360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71360)

<a id="example-capi_40c443e47b01356f"></a>
#### LMX example · `lodepng_get_bpp`

Set up RGBA colour mode with 8 bits for each of the four colour and opacity channels.

```lm2
PixelBits:
    const: @image\lodepng\LodePNGColorMode: colorMode
    return: uint
    run:
        return: image\lodepng\lodepng_get_bpp(colorMode)
```

A pixel requires 32 bits, or four bytes before compression.

[`lodepng_get_bpp`](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_40c443e47b01356f) · [Reference inputs](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L67)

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

- [`image\ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L74018)

  Copy a block of pixels of one format to another format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L74018):**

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

  Source: [SDL_surface.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1151) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73998) · [SDL_surface.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1173) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73998)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe149d9bb052e4a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertPixels](https://wiki.libsdl.org/SDL3/SDL_ConvertPixels) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L73993)

  Copy a block of pixels of one format and colorspace to another format and colorspace.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L73993):**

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

  Source: [SDL_surface.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1175) · [LMX adapter: image.lm2:73965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73965) · [SDL_surface.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1206) · [LMX adapter: image.lm2:73965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73965)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a81003e6ab2cf3c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertPixelsAndColorspace](https://wiki.libsdl.org/SDL3/SDL_ConvertPixelsAndColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L74170)

  Copy an existing surface to a new surface of the specified format.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L74170):**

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

  Source: [SDL_surface.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1093) · [LMX adapter: image.lm2:74160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74160) · [SDL_surface.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1120) · [LMX adapter: image.lm2:74160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74160)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ce4c5477724a807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertSurface](https://wiki.libsdl.org/SDL3/SDL_ConvertSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L74191)

  Copy an existing surface to a new surface of the specified format and colorspace.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L74191):**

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

  Source: [SDL_surface.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1122) · [LMX adapter: image.lm2:74175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74175) · [SDL_surface.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1149) · [LMX adapter: image.lm2:74175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283ca5c4b407141f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertSurfaceAndColorspace](https://wiki.libsdl.org/SDL3/SDL_ConvertSurfaceAndColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRGB`](../../docs/core_catalog/bindings/image.lm2#L73926)

  Get RGB values from a pixel in the specified format.

  **Call shape [`SDL_GetRGB`](../../docs/core_catalog/bindings/image.lm2#L73926):**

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

  Source: [SDL_pixels.h:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1374) · [LMX adapter: image.lm2:73913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73913) · [SDL_pixels.h:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1400) · [LMX adapter: image.lm2:73913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73913)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f68912f09d1ab75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRGB](https://wiki.libsdl.org/SDL3/SDL_GetRGB) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L73908)

  Get RGBA values from a pixel in the specified format.

  **Call shape [`SDL_GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L73908):**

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

  Source: [SDL_pixels.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1402) · [LMX adapter: image.lm2:73894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73894) · [SDL_pixels.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1432) · [LMX adapter: image.lm2:73894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_826202c117b8e394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRGBA](https://wiki.libsdl.org/SDL3/SDL_GetRGBA) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L74546)

  Get the additional alpha value used in blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L74546):**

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

  Source: [SDL_surface.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-906) · [LMX adapter: image.lm2:74537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74537) · [SDL_surface.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-921) · [LMX adapter: image.lm2:74537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e652e8a40cc5f4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceAlphaMod](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceAlphaMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapRGB`](../../docs/core_catalog/bindings/image.lm2#L74879)

  Map an RGB triple to an opaque pixel value for a given pixel format.

  **Result:** a pixel value.

  **Call shape [`SDL_MapRGB`](../../docs/core_catalog/bindings/image.lm2#L74879):**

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

  Source: [SDL_pixels.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1348) · [SDL_pixels.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1297) · [LMX adapter: image.lm2:74866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74866)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b8f5135dfe28497).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapRGB](https://wiki.libsdl.org/SDL3/SDL_MapRGB) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L74898)

  Map an RGBA quadruple to a pixel value for a given pixel format.

  **Result:** a pixel value.

  **Call shape [`SDL_MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L74898):**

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

  Source: [SDL_pixels.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1377) · [SDL_pixels.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1335) · [LMX adapter: image.lm2:74884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d3f241d5ad0b7d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapRGBA](https://wiki.libsdl.org/SDL3/SDL_MapRGBA) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L74221)

  Map an RGB triple to an opaque pixel value for a surface.

  **Result:** a pixel value.

  **Call shape [`SDL_MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L74221):**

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

  Source: [SDL_surface.h:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1590) · [LMX adapter: image.lm2:74210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74210) · [SDL_surface.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1621) · [LMX adapter: image.lm2:74210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e602f718773fd47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapSurfaceRGB](https://wiki.libsdl.org/SDL3/SDL_MapSurfaceRGB) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L74253)

  Map an RGBA quadruple to a pixel value for a surface.

  **Result:** a pixel value.

  **Call shape [`SDL_MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L74253):**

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

  Source: [SDL_surface.h:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1623) · [LMX adapter: image.lm2:74241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74241) · [SDL_surface.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1655) · [LMX adapter: image.lm2:74241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79d8e5a08e1d55f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapSurfaceRGBA](https://wiki.libsdl.org/SDL3/SDL_MapSurfaceRGBA) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L74046)

  Premultiply the alpha on a block of pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L74046):**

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

  Source: [SDL_surface.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1208) · [LMX adapter: image.lm2:74023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74023) · [SDL_surface.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1232) · [LMX adapter: image.lm2:74023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74023)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b87bf489a29ced97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PremultiplyAlpha](https://wiki.libsdl.org/SDL3/SDL_PremultiplyAlpha) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L74435)

  Premultiply the alpha in a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L74435):**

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

  Source: [SDL_surface.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1234) · [LMX adapter: image.lm2:74425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74425) · [SDL_surface.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1250) · [LMX adapter: image.lm2:74425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f73bf5d9c2c249).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PremultiplySurfaceAlpha](https://wiki.libsdl.org/SDL3/SDL_PremultiplySurfaceAlpha) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L74205)

  Set an additional alpha value used in blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L74205):**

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

  Source: [SDL_surface.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-883) · [LMX adapter: image.lm2:74196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74196) · [SDL_surface.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-904) · [LMX adapter: image.lm2:74196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61457c8ba6505295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceAlphaMod](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceAlphaMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L69196)

  Fills in 'matrix' for the given YUVColorSpace.

  **Call shape [`SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L69196):**

  ```lm2
  image\libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
  ```

  **C implementation:** [sharpyuv_csp.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-22)

  Source: [sharpyuv_csp.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-37) · [LMX adapter: image.lm2:69188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69188) · [sharpyuv_csp.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-38) · [LMX adapter: image.lm2:69188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69188)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_17429466862cc877).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L68557)

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling.

  **Call shape [`SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L68557):**

  ```lm2
  image\libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling. This is slower than standard downsampling (averaging of 4 UV values). Assumes that the image will be upsampled using a bilinear filter. If nearest neighbor is used instead, the upsampled image might look worse than with standard downsampling. r_ptr, g_ptr, b_ptr: pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. r, g and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. r, g, and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2.

  Note: 16 bit input is truncated to 14 bits before conversion to yuv. y_ptr, u_ptr, v_ptr: pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. y_stride, u_stride, v_stride: distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. width, height: width and height of the image in pixels depend on the input's rgb_bit_depth. This function calls SharpYuvConvertWithOptions with a default transfer function of kSharpYuvTransferFunctionSrgb.

  </details>

  **C implementation:** [sharpyuv.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-482)

  Source: [sharpyuv.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-113) · [LMX adapter: image.lm2:68514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514) · [sharpyuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-141) · [LMX adapter: image.lm2:68514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68514)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_aa936809a761bd06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L68593)

  **Call shape [`SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L68593):**

  ```lm2
  image\libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
  ```

  **C implementation:** [sharpyuv.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-510)

  Source: [sharpyuv.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-168) · [LMX adapter: image.lm2:68562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68562)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a3f16b6895972261).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L67506)

  Returns a pointer to a matrix for one of the predefined colorspaces.

  **Call shape [`SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L67506):**

  ```lm2
  image\libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
  ```

  <a id="worked-capi_5306b2a0a522c21d"></a>
  **LMX example · `SharpYuvGetConversionMatrix`**

  Save the address returned by `SharpYuvGetConversionMatrix` and check it before accessing the data.

  ```lm2
  const: @image\libwebp\SharpYuvConversionMatrix: address := image\libwebp\SharpYuvGetConversionMatrix(matrix_type)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [sharpyuv_csp.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-99)

  Source: [sharpyuv_csp.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-57) · [LMX adapter: image.lm2:67500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67500) · [sharpyuv_csp.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-58) · [LMX adapter: image.lm2:67500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67500)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5306b2a0a522c21d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L69770)

  Returns the library's version number, packed in hexadecimal. See SHARPYUV_VERSION.

  **Call shape [`SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L69770):**

  ```lm2
  image\libwebp\SharpYuvGetVersion()
  ```

  **C implementation:** [sharpyuv.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-29)

  Source: [sharpyuv.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-64) · [LMX adapter: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764) · [sharpyuv.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-66) · [LMX adapter: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_923c374bd2f7b612).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L69212)

  Should always be called, to initialize a fresh SharpYuvOptions structure before modification. SharpYuvOptionsInit() must have succeeded before using the 'options' object.

  **Call shape [`SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L69212):**

  ```lm2
  image\libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
  ```

  **Implementation in header:** [sharpyuv.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163) · [LMX adapter: image.lm2:69201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69201)

  Source: [sharpyuv.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-160) · [LMX adapter: image.lm2:69201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69201) · [sharpyuv.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163) · [LMX adapter: image.lm2:69201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69201)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_59aa25eea6cdbcaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69228)

  Internal, version-checked, entry point

  **Call shape [`SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69228):**

  ```lm2
  image\libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [sharpyuv.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-495)

  Source: [sharpyuv.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-156) · [LMX adapter: image.lm2:69217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69217) · [sharpyuv.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-157) · [LMX adapter: image.lm2:69217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ec3ae1364141ef06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2527)

  Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

  **Call shape [`cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2527):**

  ```lm2
  image\cute_png\cp_premultiply(input_img)
  ```

  **Implementation in header:** [cute_png.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1654) · [LMX adapter: image.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2511)

  Source: [cute_png.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-189) · [LMX adapter: image.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2511) · [cute_png.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-191) · [LMX adapter: image.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_1a750512c208ee2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L71504)

  Check if the given color info indicates the possibility of having non-opaque pixels in the PNG image. Returns true if the image can have translucent or invisible pixels (it still be opaque if it doesn't use such pixels). Returns false if the image can only have opaque pixels. In detail, it returns true only if it's a color type with alpha, or has a palette with non-opaque values, or if "key_defined" is true.

  **Call shape [`lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L71504):**

  ```lm2
  image\lodepng\lodepng_can_have_alpha(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3079)

  Source: [lodepng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-453) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-460) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c16e3d5f567de123).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:460 (lodepng: lodepng_can_have_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-460) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

- [`image\lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L71304)

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type.

  **Call shape [`lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L71304):**

  ```lm2
  image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type. See the reference manual at the end of this header file to see which color conversions are supported. return value = LodePNG error code (0 if all went ok, an error if the conversion isn't supported) The out buffer must have size (w * h * bpp + 7) / 8, where bpp is the bits per pixel of the output color type (lodepng_get_bpp). For < 8 bpp images, there should not be padding bits at the end of scanlines. For 16-bit per channel colors, uses big endian format like PNG does. Return value is LodePNG error code

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:3882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3882)

  Source: [lodepng.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-796) · [LMX adapter: image.lm2:71287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71287) · [lodepng.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-807) · [LMX adapter: image.lm2:71287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71287)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_332d60c1ae3fab47).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:807 (lodepng: lodepng_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-807) · [LMX adapter: image.lm2:71287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71287)

- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L71530)

  has it got an alpha channel? (only colortype 2 or 6)

  **Call shape [`lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L71530):**

  ```lm2
  image\lodepng\lodepng_is_alpha_type(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3063)

  Source: [lodepng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-446) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-447) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_30f6ba5737c95875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:447 (lodepng: lodepng_is_alpha_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-447) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L75944)

  indicate whether we should process iphone images back to canonical format, or just pass them through "as-is"

  **Call shape [`stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L75944):**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
  ```

  **Implementation in header:** [stb_image.h:5082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5082) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

  Source: [stb_image.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-577) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939) · [stb_image.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-579) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0648a58f911d6bc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:579 (stb: stbi_convert_iphone_png_to_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-579) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L76905)

  **Call shape [`stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L76905):**

  ```lm2
  image\stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  **Implementation in header:** [stb_image.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1389) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

  Source: [stb_image.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896) · [stb_image.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_da7cb34b0f3634d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:479 (stb: stbi_convert_wchar_to_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:76896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L75916)

  **Call shape [`stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L75916):**

  ```lm2
  image\stb\stbi_hdr_to_ldr_gamma(input_gamma)
  ```

  **Implementation in header:** [stb_image.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1644) · [LMX adapter: image.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

  Source: [stb_image.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-510) · [LMX adapter: image.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b1abc6016d0def3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:510 (stb: stbi_hdr_to_ldr_gamma)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-510) · [LMX adapter: image.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L75921)

  **Call shape [`stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L75921):**

  ```lm2
  image\stb\stbi_ldr_to_hdr_gamma(input_gamma)
  ```

  **Implementation in header:** [stb_image.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1638) · [LMX adapter: image.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

  Source: [stb_image.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-515) · [LMX adapter: image.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e788f47e5c5540ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:515 (stb: stbi_ldr_to_hdr_gamma)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-515) · [LMX adapter: image.lm2:75912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L78050)

  Returns the (currently GLSL-only) fragment shader. You can override the lighting and fogging calculations by appending data to the end of these; see the #define documentation for more information.

  **Call shape [`stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L78050):**

  ```lm2
  image\stb\stbvox_get_fragment_shader_alpha_only()
  ```

  **Implementation in header:** [stb_voxel_render.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1981) · [LMX adapter: image.lm2:78037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

  Source: [stb_voxel_render.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-520) · [LMX adapter: image.lm2:78037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037) · [stb_voxel_render.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-525) · [LMX adapter: image.lm2:78037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6e1739c7604a1c10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L81951)

  Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

  **Call shape [`tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L81951):**

  ```lm2
  image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
  ```

  **C implementation:** [tpng.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=en#line-262)

  Source: [tpng.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-43) · [LMX adapter: image.lm2:81940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81940) · [tpng.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-45) · [LMX adapter: image.lm2:81940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81940)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: tpng.h:45 (tpng: tpng_get_rgba)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-45) · [LMX adapter: image.lm2:81940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81940)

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
          uint:
              width := 0
              height := 0
          []uchar: expected := [255 0 0 255 0 255 0 128]
          @uchar: rgba := image\tpng\tpng_get_rgba(@SystemsFixtures\png[0] length(SystemsFixtures\png) @width @height)
          Standard\assert(rgba != 0 && width = 2 && height = 1)
          Standard\assert(Standard\memcmp(rgba @expected[0] 8) = 0)
          Standard\free(rgba)
          Standard\puts("PNG: opaque red and translucent green")
          return: 0
  ```

  The dimensions are 2 × 1. The pixels are (255, 0, 0, 255) and (0, 255, 0, 128). The application frees the output buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.lm3&lang=en&ref=main#line-1)

- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L75949)

  **Call shape [`stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L75949):**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
  ```

  **Implementation in header:** [stb_image.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5100) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

  Source: [stb_image.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939) · [stb_image.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_69a41aa08169ad1b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:588 (stb: stbi_convert_iphone_png_to_rgb_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:75939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

<a id="example-capi_fccffc9fb2add23b"></a>
#### LMX example · `tpng_get_rgba`

Supply eight zero bytes in place of a PNG signature. Initialize the width and height outputs to 99.

```lm2
TryPng:
    const: @uint8_t: signature
    @uint32_t: width height
    return: @uint8_t
    run:
        uint32_t: size := 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

The decoder returns a null pointer and clears both dimensions. Sizes from an earlier image cannot leak into the result.

[`tpng_get_rgba`](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b) · [Reference inputs](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L73) · [Call check](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L103)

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

- [`image\GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L74532)

  Get the color key (transparent pixel) for a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L74532):**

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

  Source: [SDL_surface.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-814) · [LMX adapter: image.lm2:74523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74523) · [SDL_surface.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-834) · [LMX adapter: image.lm2:74523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5e96ff883299726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceColorKey](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorKey) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L74562)

  Get the additional color value multiplied into blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L74562):**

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

  Source: [SDL_surface.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-863) · [LMX adapter: image.lm2:74551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74551) · [SDL_surface.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-881) · [LMX adapter: image.lm2:74551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6939738bc43bed99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceColorMod](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L75028)

  Get the colorspace used by a surface.

  **Result:** the colorspace used by the surface, or SDL_COLORSPACE_UNKNOWN if
  the surface is NULL.

  **Call shape [`SDL_GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L75028):**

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

  Source: [SDL_surface.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-289) · [LMX adapter: image.lm2:75021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75021) · [SDL_surface.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-307) · [LMX adapter: image.lm2:75021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75021)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c3ab4c95a4639b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceColorspace](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L74451)

  Set the color key (transparent pixel) in a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L74451):**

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

  Source: [SDL_surface.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-770) · [LMX adapter: image.lm2:74440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74440) · [SDL_surface.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-795) · [LMX adapter: image.lm2:74440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_083bae8c26e20b08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceColorKey](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorKey) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L74236)

  Set an additional color value multiplied into blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L74236):**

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

  Source: [SDL_surface.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-836) · [LMX adapter: image.lm2:74225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74225) · [SDL_surface.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-860) · [LMX adapter: image.lm2:74225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e859034e21feb6a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceColorMod](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L74141)

  Set the colorspace used by a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L74141):**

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

  Source: [SDL_surface.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-268) · [LMX adapter: image.lm2:74132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74132) · [SDL_surface.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-287) · [LMX adapter: image.lm2:74132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aebb3ef3ec4d3d37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceColorspace](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L75064)

  Returns whether the surface has a color key.

  **Result:** true if the surface has a color key, false otherwise.

  **Call shape [`SDL_SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L75064):**

  ```lm2
  image\sdl\SurfaceHasColorKey(input_surface)
  ```

  <a id="worked-capi_3ca8508bb4e2012a"></a>
  **LMX example · `SDL_SurfaceHasColorKey`**

  Record the answer from `SurfaceHasColorKey` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\sdl\SurfaceHasColorKey(surface)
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

  Source: [SDL_surface.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-797) · [LMX adapter: image.lm2:75043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75043) · [SDL_surface.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-812) · [LMX adapter: image.lm2:75043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75043)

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

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L71398)

  **Call shape [`lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L71398):**

  ```lm2
  image\lodepng\lodepng_color_stats_init(input_stats)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4015)

  Source: [lodepng.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:71394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71394) · [lodepng.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:71394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71394)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_9d4781193cb53721).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:897 (lodepng: lodepng_color_stats_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:71394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71394)

- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L70863)

  Get a LodePNGColorStats of the image. The stats must already have been inited. Returns error code (e.g. alloc fail) or 0 if ok.

  **Call shape [`lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L70863):**

  ```lm2
  image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4050)

  Source: [lodepng.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-899) · [LMX adapter: image.lm2:70849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70849) · [lodepng.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-901) · [LMX adapter: image.lm2:70849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70849)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e1ee1c6a5ff07ba3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:901 (lodepng: lodepng_compute_color_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-901) · [LMX adapter: image.lm2:70849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-70849)

- [`image\njIsColor`](../../docs/core_catalog/bindings/image.lm2#L71931)

  njIsColor: Return 1 if the most recently decoded image is a color image (RGB) or 0 if it is a grayscale image. If njDecode() failed, the result of njGetWidth() is undefined.

  **Call shape [`njIsColor`](../../docs/core_catalog/bindings/image.lm2#L71931):**

  ```lm2
  image\nanojpeg\njIsColor()
  ```

  **C implementation:** [nanojpeg.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-913)

  Source: [nanojpeg.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-148) · [nanojpeg.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_782971db28315e2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L71536)

  is it a grayscale type? (only colortype 0 or 4)

  **Call shape [`lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L71536):**

  ```lm2
  image\lodepng\lodepng_is_greyscale_type(input_info)
  ```

  <a id="worked-capi_d1be6f62220fd214"></a>
  **LMX example · `lodepng_is_greyscale_type`**

  Record the answer from `lodepng_is_greyscale_type` and count true results.

  ```lm2
  int: matches := 0
  uint: flag := image\lodepng\lodepng_is_greyscale_type(info)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation in original .cpp:** [lodepng.cpp:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3059)

  Source: [lodepng.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-444) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495) · [lodepng.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-445) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_d1be6f62220fd214).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:445 (lodepng: lodepng_is_greyscale_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-445) · [LMX adapter: image.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71495)

<a id="family-colors-blend"></a>
### Color blending

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c1` | Address of the packed color to modify; blending writes its result here. |
| `c2` | Overlay color including its alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L72376)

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

  **Call shape [`olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L72376):**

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

  Source: [olive.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-527) · [olive.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-418)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_b8fc14b5872f4673).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:418 (olive: olivec_blend_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-418)

[All operator groups](../operators.en.md) · [Images](image.en.md)
