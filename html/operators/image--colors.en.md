# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73772) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2235) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68687) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70011) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_olive.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70110) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| tPNG | [Help](../../docs/core_catalog/bindings/graphics_tpng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_tpng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L79777) | Decode a PNG byte buffer into allocated RGBA pixels with explicit width and height outputs. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L65726) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71669) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-colors"></a>
## Colors, palettes and pixel formats

The pixel format determines channel order and pixel size. A palette maps an index to a color; format conversion transforms the channel values themselves. RGBA8, for example, contains four eight-bit channels per pixel.

The same red color in two representations: RGBA8 bytes and four normalized float components.

```lmx
Red:
    bytes :[4]u8 [255 0 0 255]
    normalized :[4]float [1.0 0.0 0.0 1.0]
```

<a id="family-colors-palette"></a>
### Palettes and color indices

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `palette`, `surface`, `img`, `info` | Palette, associated surface or color-mode description. |
| `colors`, `firstcolor`, `ncolors` | Color array, first modified index and number of colors to write. |
| `r`, `g`, `b`, `a` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |

- [`image.CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L71902)

  Create a palette structure with the specified number of color entries.

  **Result:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  there wasn't enough memory); call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L71902):**

  ```lm2
  image.sdl\CreatePalette(input_ncolors)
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

  Source: [SDL_pixels.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1246) · [LMX adapter: image.lm2:71894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71894) · [SDL_pixels.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1264) · [LMX adapter: image.lm2:71894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dda4db35d658cee).

  <a id="reading-method-capi_7dda4db35d658cee"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L73115)

  Create a palette and associate it with a surface.

  **Result:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  the surface didn't have an index format); call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L73115):**

  ```lm2
  image.sdl\CreateSurfacePalette(input_surface)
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

  Source: [SDL_surface.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-309) · [LMX adapter: image.lm2:73107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73107) · [SDL_surface.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-338) · [LMX adapter: image.lm2:73107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d04bb859fa5eb67b).

  <a id="reading-method-capi_d04bb859fa5eb67b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L73025)

  Free a palette created with SDL_CreatePalette().

  **Call shape [`SDL_DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L73025):**

  ```lm2
  image.sdl\DestroyPalette(input_palette)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified or destroyed in another thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreatePalette

  </details>

  **C implementation:** [SDL_pixels.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1213)

  Source: [SDL_pixels.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1283) · [LMX adapter: image.lm2:73020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73020) · [SDL_pixels.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1295) · [LMX adapter: image.lm2:73020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4959884ef39a8f6f).

  <a id="reading-method-capi_4959884ef39a8f6f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L73122)

  Get the palette used by a surface.

  **Result:** a pointer to the palette used by the surface, or NULL if there is
  no palette used.

  **Call shape [`SDL_GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L73122):**

  ```lm2
  image.sdl\GetSurfacePalette(input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetSurfacePalette

  </details>

  **C implementation:** [SDL_surface.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-455)

  Source: [SDL_surface.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-363) · [LMX adapter: image.lm2:73107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73107) · [SDL_surface.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-376) · [LMX adapter: image.lm2:73107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b04dc56627df119).

  <a id="reading-method-capi_6b04dc56627df119"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L72145)

  Set a range of colors in a palette.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L72145):**

  ```lm2
  image.sdl\SetPaletteColors(input_palette input_colors input_firstcolor input_ncolors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified or destroyed in another thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_pixels.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1188)

  Source: [SDL_pixels.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1266) · [LMX adapter: image.lm2:72133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72133) · [SDL_pixels.h:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1281) · [LMX adapter: image.lm2:72133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc593b0ce3b0ddad).

  <a id="reading-method-capi_dc593b0ce3b0ddad"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L72536)

  Set the palette used by a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L72536):**

  ```lm2
  image.sdl\SetSurfacePalette(input_surface input_palette)
  ```

  <a id="worked-capi_eaf1c6c6cb2a0346"></a>
  **LMX example · `SDL_SetSurfacePalette`**

  Record the answer from `SetSurfacePalette` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.sdl\SetSurfacePalette(surface palette)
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

  Source: [SDL_surface.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-340) · [LMX adapter: image.lm2:72527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72527) · [SDL_surface.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-361) · [LMX adapter: image.lm2:72527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf1c6c6cb2a0346).

  <a id="reading-method-capi_eaf1c6c6cb2a0346"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2422)

  converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

  **Call shape [`cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2422):**

  ```lm2
  image.cute_png\cp_depallete_indexed_image(input_img)
  ```

  **Implementation in header:** [cute_png.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1551) · [LMX adapter: image.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2416)

  Source: [cute_png.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-185) · [LMX adapter: image.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2416) · [cute_png.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-187) · [LMX adapter: image.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2416)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_97f6352b0124b7f7).

  <a id="reading-method-capi_97f6352b0124b7f7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L69671)

  only returns true if there is a palette and there is a value in the palette with alpha < 255. Loops through the palette to check this.

  **Call shape [`lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L69671):**

  ```lm2
  image.lodepng\lodepng_has_palette_alpha(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3071)

  Source: [lodepng.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-450) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-452) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_6e0d2b2b7b32df77).

  <a id="reading-method-capi_6e0d2b2b7b32df77"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L69689)

  has it got a palette? (only colortype 3)

  **Call shape [`lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L69689):**

  ```lm2
  image.lodepng\lodepng_is_palette_type(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3067)

  Source: [lodepng.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-448) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-449) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e83b982bac299758).

  <a id="reading-method-capi_e83b982bac299758"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L68991)

  add 1 color to the palette

  **Call shape [`lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L68991):**

  ```lm2
  image.lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3033)

  Source: [lodepng.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-435) · [LMX adapter: image.lm2:68980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68980) · [lodepng.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-436) · [LMX adapter: image.lm2:68980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68980)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_88412c455afefd04).

  <a id="reading-method-capi_88412c455afefd04"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L69536)

  **Call shape [`lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L69536):**

  ```lm2
  image.lodepng\lodepng_palette_clear(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3027)

  Source: [lodepng.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:69521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69521) · [lodepng.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:69521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ac0d0dc6a5142870).

  <a id="reading-method-capi_ac0d0dc6a5142870"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-colors-layout"></a>
### Channels and pixel formats

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Channel bit masks and bits per pixel, describing component positions in a packed value. |
| `info`, `color`, `source`, `dest` | Color-mode description; source/dest select the source and destination descriptions when copying. |
| `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |

- [`image.GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L71921)

  Convert one of the enumerated pixel formats to a bpp value and RGBA masks.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L71921):**

  ```lm2
  image.sdl\GetMasksForPixelFormat(input_format input_bpp input_Rmask input_Gmask input_Bmask input_Amask)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPixelFormatForMasks

  </details>

  **C implementation:** [SDL_pixels.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-227)

  Source: [SDL_pixels.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1187) · [LMX adapter: image.lm2:71907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71907) · [SDL_pixels.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1205) · [LMX adapter: image.lm2:71907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26c17346633e4a81).

  <a id="reading-method-capi_26c17346633e4a81"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L71863)

  Create an SDL_PixelFormatDetails structure corresponding to a pixel format.

  **Result:** a pointer to a SDL_PixelFormatDetails structure or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L71863):**

  ```lm2
  image.sdl\GetPixelFormatDetails(input_format)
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

  Source: [SDL_pixels.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1229) · [LMX adapter: image.lm2:71855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71855) · [SDL_pixels.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1244) · [LMX adapter: image.lm2:71855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71855)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e495d56dd825924f).

  <a id="reading-method-capi_e495d56dd825924f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L71976)

  Convert a bpp value and RGBA masks to an enumerated pixel format.

  **Result:** the SDL_PixelFormat value corresponding to the format masks, or
  SDL_PIXELFORMAT_UNKNOWN if there isn't a match.

  **Call shape [`SDL_GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L71976):**

  ```lm2
  image.sdl\GetPixelFormatForMasks(input_bpp input_Rmask input_Gmask input_Bmask input_Amask)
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

  Source: [SDL_pixels.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1207) · [LMX adapter: image.lm2:71963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71963) · [SDL_pixels.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1227) · [LMX adapter: image.lm2:71963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71963)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a43aebb44abde1e0).

  <a id="reading-method-capi_a43aebb44abde1e0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L71851)

  Get the human readable name of a pixel format.

  **Result:** the human readable name of the specified pixel format or
  "SDL_PIXELFORMAT_UNKNOWN" if the format isn't recognized.

  **Call shape [`SDL_GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L71851):**

  ```lm2
  image.sdl\GetPixelFormatName(input_format)
  ```

  <a id="worked-capi_008137ac04619b58"></a>
  **LMX example · `SDL_GetPixelFormatName`**

  An image has three bytes per pixel in red, green, blue order. Look up the SDL format name by code.

  ```lm2
  PixelLabel:
      return: const: @char
      run:
          format :image.sdl\SDL_PixelFormat 0x17101803
          return: image.sdl\GetPixelFormatName(format)
  ```

  The result is SDL_PIXELFORMAT_RGB24. This format has no alpha channel.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_pixels.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-152)

  Source: [SDL_pixels.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1174) · [LMX adapter: image.lm2:71843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71843) · [SDL_pixels.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1185) · [LMX adapter: image.lm2:71843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_008137ac04619b58).

  <a id="reading-method-capi_008137ac04619b58"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69525)

  **Call shape [`lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69525):**

  ```lm2
  image.lodepng\lodepng_color_mode_cleanup(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2979)

  Source: [lodepng.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:69521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69521) · [lodepng.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:69521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_fc57ef08b0f98dba).

  <a id="reading-method-capi_fc57ef08b0f98dba"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L68975)

  return value is error code (0 means no error)

  **Call shape [`lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L68975):**

  ```lm2
  image.lodepng\lodepng_color_mode_copy(input_dest input_source)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2983)

  Source: [lodepng.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-429) · [LMX adapter: image.lm2:68967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68967) · [lodepng.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-430) · [LMX adapter: image.lm2:68967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68967)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_18d4416629671d8e).

  <a id="reading-method-capi_18d4416629671d8e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L69531)

  init, cleanup and copy functions to use with this struct

  **Call shape [`lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L69531):**

  ```lm2
  image.lodepng\lodepng_color_mode_init(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2952)

  Source: [lodepng.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-426) · [LMX adapter: image.lm2:69521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69521) · [lodepng.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-427) · [LMX adapter: image.lm2:69521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_55414170957336cc).

  <a id="reading-method-capi_55414170957336cc"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L68848)

  Makes a temporary LodePNGColorMode that does not need cleanup (no palette)

  **Call shape [`lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L68848):**

  ```lm2
  image.lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2994)

  Source: [lodepng.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-431) · [LMX adapter: image.lm2:68840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68840) · [lodepng.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-432) · [LMX adapter: image.lm2:68840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68840)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e327dbdff60bc235).

  <a id="reading-method-capi_e327dbdff60bc235"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L69657)

  get the total amount of bits per pixel, based on colortype and bitdepth in the struct

  **Call shape [`lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L69657):**

  ```lm2
  image.lodepng\lodepng_get_bpp(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3051)

  Source: [lodepng.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-439) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-440) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_40c443e47b01356f).

  <a id="reading-method-capi_40c443e47b01356f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L69664)

  get the amount of color channels used, based on colortype in the struct. If a palette is used, it counts as 1 channel.

  **Call shape [`lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L69664):**

  ```lm2
  image.lodepng\lodepng_get_channels(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3055)

  Source: [lodepng.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-441) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-443) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_37cb345e892fbf98).

  <a id="reading-method-capi_37cb345e892fbf98"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L69516)

  Returns the byte size of a raw image buffer with given width, height and color mode

  **Call shape [`lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L69516):**

  ```lm2
  image.lodepng\lodepng_get_raw_size(input_w input_h input_color)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3091)

  Source: [lodepng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-461) · [LMX adapter: image.lm2:69507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69507) · [lodepng.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-462) · [LMX adapter: image.lm2:69507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69507)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0038fb10a1c85897).

  <a id="reading-method-capi_0038fb10a1c85897"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="example-capi_40c443e47b01356f"></a>
#### LMX example · `lodepng_get_bpp`

Set up RGBA colour mode with 8 bits for each of the four colour and opacity channels.

```lm2
PixelBits:
    const: colorMode :@image.lodepng\LodePNGColorMode
    return: uint
    run:
        return: image.lodepng\lodepng_get_bpp(colorMode)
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

- [`image.ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L72050)

  Copy a block of pixels of one format to another format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L72050):**

  ```lm2
  image.sdl\ConvertPixels(input_width input_height input_src_format input_src input_src_pitch input_dst_format input_dst input_dst_pitch)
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

  Source: [SDL_surface.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1151) · [LMX adapter: image.lm2:72030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72030) · [SDL_surface.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1173) · [LMX adapter: image.lm2:72030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe149d9bb052e4a7).

  <a id="reading-method-capi_fe149d9bb052e4a7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L72025)

  Copy a block of pixels of one format and colorspace to another format and colorspace.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L72025):**

  ```lm2
  image.sdl\ConvertPixelsAndColorspace(input_width input_height input_src_format input_src_colorspace input_src_properties input_src input_src_pitch input_dst_format input_dst_colorspace input_dst_properties input_dst input_dst_pitch)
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

  Source: [SDL_surface.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1175) · [LMX adapter: image.lm2:71997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71997) · [SDL_surface.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1206) · [LMX adapter: image.lm2:71997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a81003e6ab2cf3c9).

  <a id="reading-method-capi_a81003e6ab2cf3c9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L72202)

  Copy an existing surface to a new surface of the specified format.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L72202):**

  ```lm2
  image.sdl\ConvertSurface(input_surface input_format)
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

  Source: [SDL_surface.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1093) · [LMX adapter: image.lm2:72192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72192) · [SDL_surface.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1120) · [LMX adapter: image.lm2:72192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72192)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ce4c5477724a807).

  <a id="reading-method-capi_8ce4c5477724a807"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L72223)

  Copy an existing surface to a new surface of the specified format and colorspace.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L72223):**

  ```lm2
  image.sdl\ConvertSurfaceAndColorspace(input_surface input_format input_palette input_colorspace input_props)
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

  Source: [SDL_surface.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1122) · [LMX adapter: image.lm2:72207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72207) · [SDL_surface.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1149) · [LMX adapter: image.lm2:72207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283ca5c4b407141f).

  <a id="reading-method-capi_283ca5c4b407141f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.GetRGB`](../../docs/core_catalog/bindings/image.lm2#L71958)

  Get RGB values from a pixel in the specified format.

  **Call shape [`SDL_GetRGB`](../../docs/core_catalog/bindings/image.lm2#L71958):**

  ```lm2
  image.sdl\GetRGB(input_pixelvalue input_format input_palette input_r input_g input_b)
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

  Source: [SDL_pixels.h:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1374) · [LMX adapter: image.lm2:71945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71945) · [SDL_pixels.h:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1400) · [LMX adapter: image.lm2:71945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71945)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f68912f09d1ab75).

  <a id="reading-method-capi_8f68912f09d1ab75"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L71940)

  Get RGBA values from a pixel in the specified format.

  **Call shape [`SDL_GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L71940):**

  ```lm2
  image.sdl\GetRGBA(input_pixelvalue input_format input_palette input_r input_g input_b input_a)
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

  Source: [SDL_pixels.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1402) · [LMX adapter: image.lm2:71926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71926) · [SDL_pixels.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1432) · [LMX adapter: image.lm2:71926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_826202c117b8e394).

  <a id="reading-method-capi_826202c117b8e394"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L72578)

  Get the additional alpha value used in blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L72578):**

  ```lm2
  image.sdl\GetSurfaceAlphaMod(input_surface input_alpha)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceColorMod
  sa: SDL_SetSurfaceAlphaMod

  </details>

  **C implementation:** [SDL_surface.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-864)

  Source: [SDL_surface.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-906) · [LMX adapter: image.lm2:72569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72569) · [SDL_surface.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-921) · [LMX adapter: image.lm2:72569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72569)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e652e8a40cc5f4f).

  <a id="reading-method-capi_0e652e8a40cc5f4f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.MapRGB`](../../docs/core_catalog/bindings/image.lm2#L72911)

  Map an RGB triple to an opaque pixel value for a given pixel format.

  **Result:** a pixel value.

  **Call shape [`SDL_MapRGB`](../../docs/core_catalog/bindings/image.lm2#L72911):**

  ```lm2
  image.sdl\MapRGB(input_format input_palette input_r input_g input_b)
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

  Source: [SDL_pixels.c:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1348) · [SDL_pixels.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1297) · [LMX adapter: image.lm2:72898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b8f5135dfe28497).

  <a id="reading-method-capi_4b8f5135dfe28497"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L72930)

  Map an RGBA quadruple to a pixel value for a given pixel format.

  **Result:** a pixel value.

  **Call shape [`SDL_MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L72930):**

  ```lm2
  image.sdl\MapRGBA(input_format input_palette input_r input_g input_b input_a)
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

  Source: [SDL_pixels.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1377) · [SDL_pixels.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pixels.h&lang=en#line-1335) · [LMX adapter: image.lm2:72916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d3f241d5ad0b7d0).

  <a id="reading-method-capi_6d3f241d5ad0b7d0"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L72253)

  Map an RGB triple to an opaque pixel value for a surface.

  **Result:** a pixel value.

  **Call shape [`SDL_MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L72253):**

  ```lm2
  image.sdl\MapSurfaceRGB(input_surface input_r input_g input_b)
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

  Source: [SDL_surface.h:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1590) · [LMX adapter: image.lm2:72242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72242) · [SDL_surface.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1621) · [LMX adapter: image.lm2:72242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e602f718773fd47).

  <a id="reading-method-capi_9e602f718773fd47"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L72285)

  Map an RGBA quadruple to a pixel value for a surface.

  **Result:** a pixel value.

  **Call shape [`SDL_MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L72285):**

  ```lm2
  image.sdl\MapSurfaceRGBA(input_surface input_r input_g input_b input_a)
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

  Source: [SDL_surface.h:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1623) · [LMX adapter: image.lm2:72273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72273) · [SDL_surface.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1655) · [LMX adapter: image.lm2:72273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72273)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79d8e5a08e1d55f9).

  <a id="reading-method-capi_79d8e5a08e1d55f9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L72078)

  Premultiply the alpha on a block of pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L72078):**

  ```lm2
  image.sdl\PremultiplyAlpha(input_width input_height input_src_format input_src input_src_pitch input_dst_format input_dst input_dst_pitch input_linear)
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

  Source: [SDL_surface.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1208) · [LMX adapter: image.lm2:72055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72055) · [SDL_surface.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1232) · [LMX adapter: image.lm2:72055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72055)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b87bf489a29ced97).

  <a id="reading-method-capi_b87bf489a29ced97"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L72467)

  Premultiply the alpha in a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L72467):**

  ```lm2
  image.sdl\PremultiplySurfaceAlpha(input_surface input_linear)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is safe to use with src == dst, but not for other overlapping areas.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2674)

  Source: [SDL_surface.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1234) · [LMX adapter: image.lm2:72457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72457) · [SDL_surface.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-1250) · [LMX adapter: image.lm2:72457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f73bf5d9c2c249).

  <a id="reading-method-capi_04f73bf5d9c2c249"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L72237)

  Set an additional alpha value used in blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L72237):**

  ```lm2
  image.sdl\SetSurfaceAlphaMod(input_surface input_alpha)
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

  Source: [SDL_surface.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-883) · [LMX adapter: image.lm2:72228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72228) · [SDL_surface.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-904) · [LMX adapter: image.lm2:72228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72228)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61457c8ba6505295).

  <a id="reading-method-capi_61457c8ba6505295"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L67372)

  Fills in 'matrix' for the given YUVColorSpace.

  **Call shape [`SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L67372):**

  ```lm2
  image.libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
  ```

  **C implementation:** [sharpyuv_csp.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-22)

  Source: [sharpyuv_csp.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-37) · [LMX adapter: image.lm2:67364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67364) · [sharpyuv_csp.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-38) · [LMX adapter: image.lm2:67364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67364)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_17429466862cc877).

  <a id="reading-method-capi_17429466862cc877"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L66733)

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling.

  **Call shape [`SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L66733):**

  ```lm2
  image.libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling. This is slower than standard downsampling (averaging of 4 UV values). Assumes that the image will be upsampled using a bilinear filter. If nearest neighbor is used instead, the upsampled image might look worse than with standard downsampling. r_ptr, g_ptr, b_ptr: pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. r, g and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. r, g, and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2.

  Note: 16 bit input is truncated to 14 bits before conversion to yuv. y_ptr, u_ptr, v_ptr: pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. y_stride, u_stride, v_stride: distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. width, height: width and height of the image in pixels depend on the input's rgb_bit_depth. This function calls SharpYuvConvertWithOptions with a default transfer function of kSharpYuvTransferFunctionSrgb.

  </details>

  **C implementation:** [sharpyuv.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-482)

  Source: [sharpyuv.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-113) · [LMX adapter: image.lm2:66690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66690) · [sharpyuv.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-141) · [LMX adapter: image.lm2:66690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66690)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_aa936809a761bd06).

  <a id="reading-method-capi_aa936809a761bd06"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L66769)

  **Call shape [`SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L66769):**

  ```lm2
  image.libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
  ```

  **C implementation:** [sharpyuv.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-510)

  Source: [sharpyuv.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-168) · [LMX adapter: image.lm2:66738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66738)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a3f16b6895972261).

  <a id="reading-method-capi_a3f16b6895972261"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L66186)

  Returns a pointer to a matrix for one of the predefined colorspaces.

  **Call shape [`SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L66186):**

  ```lm2
  image.libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
  ```

  <a id="worked-capi_5306b2a0a522c21d"></a>
  **LMX example · `SharpYuvGetConversionMatrix`**

  Save the address returned by `SharpYuvGetConversionMatrix` and check it before accessing the data.

  ```lm2
  const: address :@image.libwebp\SharpYuvConversionMatrix image.libwebp\SharpYuvGetConversionMatrix(matrix_type)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [sharpyuv_csp.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-99)

  Source: [sharpyuv_csp.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-57) · [LMX adapter: image.lm2:66180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66180) · [sharpyuv_csp.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.h&lang=en#line-58) · [LMX adapter: image.lm2:66180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66180)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5306b2a0a522c21d).

  <a id="reading-method-capi_5306b2a0a522c21d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L67946)

  Returns the library's version number, packed in hexadecimal. See SHARPYUV_VERSION.

  **Call shape [`SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L67946):**

  ```lm2
  image.libwebp\SharpYuvGetVersion()
  ```

  **C implementation:** [sharpyuv.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-29)

  Source: [sharpyuv.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-64) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940) · [sharpyuv.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-66) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67940)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_923c374bd2f7b612).

  <a id="reading-method-capi_923c374bd2f7b612"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L67388)

  Should always be called, to initialize a fresh SharpYuvOptions structure before modification. SharpYuvOptionsInit() must have succeeded before using the 'options' object.

  **Call shape [`SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L67388):**

  ```lm2
  image.libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
  ```

  **Implementation in header:** [sharpyuv.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163) · [LMX adapter: image.lm2:67377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67377)

  Source: [sharpyuv.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-160) · [LMX adapter: image.lm2:67377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67377) · [sharpyuv.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163) · [LMX adapter: image.lm2:67377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67377)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_59aa25eea6cdbcaa).

  <a id="reading-method-capi_59aa25eea6cdbcaa"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L67404)

  Internal, version-checked, entry point

  **Call shape [`SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L67404):**

  ```lm2
  image.libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [sharpyuv.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-495)

  Source: [sharpyuv.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-156) · [LMX adapter: image.lm2:67393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67393) · [sharpyuv.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-157) · [LMX adapter: image.lm2:67393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67393)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ec3ae1364141ef06).

  <a id="reading-method-capi_ec3ae1364141ef06"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2411)

  Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

  **Call shape [`cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2411):**

  ```lm2
  image.cute_png\cp_premultiply(input_img)
  ```

  **Implementation in header:** [cute_png.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1654) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

  Source: [cute_png.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-189) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395) · [cute_png.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-191) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_1a750512c208ee2c).

  <a id="reading-method-capi_1a750512c208ee2c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L69651)

  Check if the given color info indicates the possibility of having non-opaque pixels in the PNG image. Returns true if the image can have translucent or invisible pixels (it still be opaque if it doesn't use such pixels). Returns false if the image can only have opaque pixels. In detail, it returns true only if it's a color type with alpha, or has a palette with non-opaque values, or if "key_defined" is true.

  **Call shape [`lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L69651):**

  ```lm2
  image.lodepng\lodepng_can_have_alpha(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3079)

  Source: [lodepng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-453) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-460) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c16e3d5f567de123).

  <a id="reading-method-capi_c16e3d5f567de123"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L69451)

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type.

  **Call shape [`lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L69451):**

  ```lm2
  image.lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type. See the reference manual at the end of this header file to see which color conversions are supported. return value = LodePNG error code (0 if all went ok, an error if the conversion isn't supported) The out buffer must have size (w * h * bpp + 7) / 8, where bpp is the bits per pixel of the output color type (lodepng_get_bpp). For < 8 bpp images, there should not be padding bits at the end of scanlines. For 16-bit per channel colors, uses big endian format like PNG does. Return value is LodePNG error code

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:3882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3882)

  Source: [lodepng.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-796) · [LMX adapter: image.lm2:69434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69434) · [lodepng.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-807) · [LMX adapter: image.lm2:69434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69434)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_332d60c1ae3fab47).

  <a id="reading-method-capi_332d60c1ae3fab47"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L69677)

  has it got an alpha channel? (only colortype 2 or 6)

  **Call shape [`lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L69677):**

  ```lm2
  image.lodepng\lodepng_is_alpha_type(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3063)

  Source: [lodepng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-446) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-447) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_30f6ba5737c95875).

  <a id="reading-method-capi_30f6ba5737c95875"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L73922)

  indicate whether we should process iphone images back to canonical format, or just pass them through "as-is"

  **Call shape [`stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L73922):**

  ```lm2
  image.stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
  ```

  **Implementation in header:** [stb_image.h:5082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5082) · [LMX adapter: image.lm2:73917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73917)

  Source: [stb_image.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-577) · [LMX adapter: image.lm2:73917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73917) · [stb_image.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-579) · [LMX adapter: image.lm2:73917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0648a58f911d6bc7).

  <a id="reading-method-capi_0648a58f911d6bc7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L74883)

  **Call shape [`stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L74883):**

  ```lm2
  image.stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  **Implementation in header:** [stb_image.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1389) · [LMX adapter: image.lm2:74874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74874)

  Source: [stb_image.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:74874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74874) · [stb_image.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:74874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_da7cb34b0f3634d0).

  <a id="reading-method-capi_da7cb34b0f3634d0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L73894)

  **Call shape [`stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L73894):**

  ```lm2
  image.stb\stbi_hdr_to_ldr_gamma(input_gamma)
  ```

  **Implementation in header:** [stb_image.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1644) · [LMX adapter: image.lm2:73890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73890)

  Source: [stb_image.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-510) · [LMX adapter: image.lm2:73890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b1abc6016d0def3c).

  <a id="reading-method-capi_b1abc6016d0def3c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L73899)

  **Call shape [`stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L73899):**

  ```lm2
  image.stb\stbi_ldr_to_hdr_gamma(input_gamma)
  ```

  **Implementation in header:** [stb_image.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1638) · [LMX adapter: image.lm2:73890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73890)

  Source: [stb_image.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-515) · [LMX adapter: image.lm2:73890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e788f47e5c5540ce).

  <a id="reading-method-capi_e788f47e5c5540ce"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L76028)

  Returns the (currently GLSL-only) fragment shader. You can override the lighting and fogging calculations by appending data to the end of these; see the #define documentation for more information.

  **Call shape [`stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L76028):**

  ```lm2
  image.stb\stbvox_get_fragment_shader_alpha_only()
  ```

  **Implementation in header:** [stb_voxel_render.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1981) · [LMX adapter: image.lm2:76015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76015)

  Source: [stb_voxel_render.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-520) · [LMX adapter: image.lm2:76015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76015) · [stb_voxel_render.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-525) · [LMX adapter: image.lm2:76015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6e1739c7604a1c10).

  <a id="reading-method-capi_6e1739c7604a1c10"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L79792)

  Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

  **Call shape [`tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L79792):**

  ```lm2
  image.tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
  ```

  **C implementation:** [tpng.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=en#line-262)

  Source: [tpng.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-43) · [LMX adapter: image.lm2:79781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79781) · [tpng.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-45) · [LMX adapter: image.lm2:79781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79781)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b).

  <a id="reading-method-capi_fccffc9fb2add23b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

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
          expected :[]uchar [255 0 0 255 0 255 0 128]
          rgba :@uchar image.tpng\tpng_get_rgba(@(more_systems_media.SystemsFixtures\png[0]) length(more_systems_media.SystemsFixtures\png) @width @height)
          standard.assert(rgba != 0 && width = 2 && height = 1)
          standard.assert(standard.memcmp(rgba @expected[0] 8) = 0)
          standard.free(rgba)
          standard.puts("PNG: opaque red and translucent green")
          return: 0
  ```

  The dimensions are 2 × 1. The pixels are (255, 0, 0, 255) and (0, 255, 0, 128). The application frees the output buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.lm3&lang=en&ref=main#line-1)

- [`image.stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L73927)

  **Call shape [`stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L73927):**

  ```lm2
  image.stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
  ```

  **Implementation in header:** [stb_image.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5100) · [LMX adapter: image.lm2:73917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73917)

  Source: [stb_image.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:73917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73917) · [stb_image.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:73917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_69a41aa08169ad1b).

  <a id="reading-method-capi_69a41aa08169ad1b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="example-capi_fccffc9fb2add23b"></a>
#### LMX example · `tpng_get_rgba`

Supply eight zero bytes in place of a PNG signature. Initialize the width and height outputs to 99.

```lm2
TryPng:
    const: signature :@uint8_t
    @uint32_t: width height
    return: @uint8_t
    run:
        size :uint32_t 8
        return: image.tpng\tpng_get_rgba(signature size width height)
```

The decoder returns a null pointer and clears both dimensions. Sizes from an earlier image cannot leak into the result.

[`tpng_get_rgba`](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b) · [Reference inputs](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L64) · [Call check](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L91)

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

- [`image.GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L72564)

  Get the color key (transparent pixel) for a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L72564):**

  ```lm2
  image.sdl\GetSurfaceColorKey(input_surface input_key)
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

  Source: [SDL_surface.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-814) · [LMX adapter: image.lm2:72555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72555) · [SDL_surface.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-834) · [LMX adapter: image.lm2:72555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5e96ff883299726).

  <a id="reading-method-capi_e5e96ff883299726"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L72594)

  Get the additional color value multiplied into blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L72594):**

  ```lm2
  image.sdl\GetSurfaceColorMod(input_surface input_r input_g input_b)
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

  Source: [SDL_surface.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-863) · [LMX adapter: image.lm2:72583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72583) · [SDL_surface.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-881) · [LMX adapter: image.lm2:72583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6939738bc43bed99).

  <a id="reading-method-capi_6939738bc43bed99"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L73060)

  Get the colorspace used by a surface.

  **Result:** the colorspace used by the surface, or SDL_COLORSPACE_UNKNOWN if
  the surface is NULL.

  **Call shape [`SDL_GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L73060):**

  ```lm2
  image.sdl\GetSurfaceColorspace(input_surface)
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

  Source: [SDL_surface.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-289) · [LMX adapter: image.lm2:73053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73053) · [SDL_surface.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-307) · [LMX adapter: image.lm2:73053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73053)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c3ab4c95a4639b4).

  <a id="reading-method-capi_6c3ab4c95a4639b4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L72483)

  Set the color key (transparent pixel) in a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L72483):**

  ```lm2
  image.sdl\SetSurfaceColorKey(input_surface input_enabled input_key)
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

  Source: [SDL_surface.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-770) · [LMX adapter: image.lm2:72472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72472) · [SDL_surface.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-795) · [LMX adapter: image.lm2:72472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_083bae8c26e20b08).

  <a id="reading-method-capi_083bae8c26e20b08"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L72268)

  Set an additional color value multiplied into blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L72268):**

  ```lm2
  image.sdl\SetSurfaceColorMod(input_surface input_r input_g input_b)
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

  Source: [SDL_surface.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-836) · [LMX adapter: image.lm2:72257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72257) · [SDL_surface.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-860) · [LMX adapter: image.lm2:72257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72257)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e859034e21feb6a8).

  <a id="reading-method-capi_e859034e21feb6a8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L72173)

  Set the colorspace used by a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L72173):**

  ```lm2
  image.sdl\SetSurfaceColorspace(input_surface input_colorspace)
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

  Source: [SDL_surface.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-268) · [LMX adapter: image.lm2:72164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72164) · [SDL_surface.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-287) · [LMX adapter: image.lm2:72164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aebb3ef3ec4d3d37).

  <a id="reading-method-capi_aebb3ef3ec4d3d37"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L73096)

  Returns whether the surface has a color key.

  **Result:** true if the surface has a color key, false otherwise.

  **Call shape [`SDL_SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L73096):**

  ```lm2
  image.sdl\SurfaceHasColorKey(input_surface)
  ```

  <a id="worked-capi_3ca8508bb4e2012a"></a>
  **LMX example · `SDL_SurfaceHasColorKey`**

  Record the answer from `SurfaceHasColorKey` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.sdl\SurfaceHasColorKey(surface)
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

  Source: [SDL_surface.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-797) · [LMX adapter: image.lm2:73075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73075) · [SDL_surface.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=en#line-812) · [LMX adapter: image.lm2:73075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73075)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ca8508bb4e2012a).

  <a id="reading-method-capi_3ca8508bb4e2012a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-colors-statistics"></a>
### Color composition and image statistics

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `image`, `w`, `h` | Input pixels and image dimensions. |
| `info`, `mode_in` | Color-mode description used to read pixels or test a color type. |
| `stats` | Mutable color statistics accumulated while analyzing the image. |

- [`image.lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L69545)

  **Call shape [`lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L69545):**

  ```lm2
  image.lodepng\lodepng_color_stats_init(input_stats)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4015)

  Source: [lodepng.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:69541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69541) · [lodepng.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:69541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69541)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_9d4781193cb53721).

  <a id="reading-method-capi_9d4781193cb53721"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L69010)

  Get a LodePNGColorStats of the image. The stats must already have been inited. Returns error code (e.g. alloc fail) or 0 if ok.

  **Call shape [`lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L69010):**

  ```lm2
  image.lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4050)

  Source: [lodepng.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-899) · [LMX adapter: image.lm2:68996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68996) · [lodepng.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-901) · [LMX adapter: image.lm2:68996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68996)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e1ee1c6a5ff07ba3).

  <a id="reading-method-capi_e1ee1c6a5ff07ba3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.njIsColor`](../../docs/core_catalog/bindings/image.lm2#L70057)

  njIsColor: Return 1 if the most recently decoded image is a color image (RGB) or 0 if it is a grayscale image. If njDecode() failed, the result of njGetWidth() is undefined.

  **Call shape [`njIsColor`](../../docs/core_catalog/bindings/image.lm2#L70057):**

  ```lm2
  image.nanojpeg\njIsColor()
  ```

  **C implementation:** [nanojpeg.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-913)

  Source: [nanojpeg.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-148) · [nanojpeg.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_782971db28315e2c).

  <a id="reading-method-capi_782971db28315e2c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L69683)

  is it a grayscale type? (only colortype 0 or 4)

  **Call shape [`lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L69683):**

  ```lm2
  image.lodepng\lodepng_is_greyscale_type(input_info)
  ```

  <a id="worked-capi_d1be6f62220fd214"></a>
  **LMX example · `lodepng_is_greyscale_type`**

  Record the answer from `lodepng_is_greyscale_type` and count true results.

  ```lm2
  matches :int 0
  flag :uint image.lodepng\lodepng_is_greyscale_type(info)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation in original .cpp:** [lodepng.cpp:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3059)

  Source: [lodepng.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-444) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642) · [lodepng.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-445) · [LMX adapter: image.lm2:69642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_d1be6f62220fd214).

  <a id="reading-method-capi_d1be6f62220fd214"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-colors-blend"></a>
### Color blending

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c1` | Address of the packed color to modify; blending writes its result here. |
| `c2` | Overlay color including its alpha. |

- [`image.olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L70506)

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

  **Call shape [`olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L70506):**

  ```lm2
  image.olive\olivec_blend_color(input_c1 input_c2)
  ```

  <a id="worked-capi_b8fc14b5872f4673"></a>
  **LMX example · `olivec_blend_color`**

  Count calls to `olivec_blend_color` while processing the next item.

  ```lm2
  if: hasItem
      image.olive\olivec_blend_color(c1 c2)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [olive.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-535)

  Source: [olive.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-527) · [olive.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-418)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_b8fc14b5872f4673).

  <a id="reading-method-capi_b8fc14b5872f4673"></a>

  [Explore: How vector shapes turn into pixels on a screen](../read.html?doc=html/reading/raster-vector.en.md&lang=en)

[All operator groups](../operators.en.md) · [Images](image.en.md)
