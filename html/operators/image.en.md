# Images

Images — the cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec and tPNG libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L77065) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2337) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71783) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73183) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73281) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74883) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L75247)

  Allocate a new surface with a specific pixel format.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L75247):**

  ```lm2
  image\sdl\CreateSurface(input_width input_height input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-195)

  Source: [SDL_surface.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L192) · [SDL_surface.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b834c71246af6d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateSurface](https://wiki.libsdl.org/SDL3/SDL_CreateSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\CreateSurfaceFrom`](../../docs/core_catalog/bindings/image.lm2#L75357)

  Allocate a new surface with a specific pixel format and existing pixel data.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_CreateSurfaceFrom`](../../docs/core_catalog/bindings/image.lm2#L75357):**

  ```lm2
  image\sdl\CreateSurfaceFrom(input_width input_height input_format input_pixels input_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-253)

  Source: [SDL_surface.c:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L249) · [SDL_surface.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00e5e79faeab20dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateSurfaceFrom](https://wiki.libsdl.org/SDL3/SDL_CreateSurfaceFrom) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L76438)

  Free a surface.

  **Call shape [`SDL_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L76438):**

  ```lm2
  image\sdl\DestroySurface(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:3069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-3069)

  Source: [SDL_surface.c:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L3066) · [SDL_surface.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7e433af554a6353).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroySurface](https://wiki.libsdl.org/SDL3/SDL_DestroySurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DuplicateSurface`](../../docs/core_catalog/bindings/image.lm2#L76343)

  Creates a new surface identical to the existing surface.

  **Result:** a copy of the surface or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_DuplicateSurface`](../../docs/core_catalog/bindings/image.lm2#L76343):**

  ```lm2
  image\sdl\DuplicateSurface(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2221)

  Source: [SDL_surface.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1050) · [SDL_surface.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e071683c79ced76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DuplicateSurface](https://wiki.libsdl.org/SDL3/SDL_DuplicateSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\BlitSurface`](../../docs/core_catalog/bindings/image.lm2#L76012)

  Performs a fast blit from the source surface to the destination surface with clipping.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurface`](../../docs/core_catalog/bindings/image.lm2#L76012):**

  ```lm2
  image\sdl\BlitSurface(input_src input_srcrect input_dst input_dstrect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1026)

  Source: [SDL_surface.h:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1331) · [SDL_surface.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b7fa07421a45bb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurface](https://wiki.libsdl.org/SDL3/SDL_BlitSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurface9Grid`](../../docs/core_catalog/bindings/image.lm2#L75991)

  Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurface9Grid`](../../docs/core_catalog/bindings/image.lm2#L75991):**

  ```lm2
  image\sdl\BlitSurface9Grid(input_src input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_scaleMode input_dst input_dstrect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1587)

  Source: [SDL_surface.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1554) · [SDL_surface.h:1588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba0da467e7d1e5b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurface9Grid](https://wiki.libsdl.org/SDL3/SDL_BlitSurface9Grid) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceTiled`](../../docs/core_catalog/bindings/image.lm2#L76024)

  Perform a tiled blit to a destination surface, which may be of a different format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurfaceTiled`](../../docs/core_catalog/bindings/image.lm2#L76024):**

  ```lm2
  image\sdl\BlitSurfaceTiled(input_src input_srcrect input_dst input_dstrect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1362)

  Source: [SDL_surface.h:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1500) · [SDL_surface.h:1523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6945a99db09cc76b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurfaceTiled](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceTiled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/image.lm2#L76035)

  Perform low-level surface blitting only.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/image.lm2#L76035):**

  ```lm2
  image\sdl\BlitSurfaceUnchecked(input_src input_srcrect input_dst input_dstrect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1016)

  Source: [SDL_surface.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1005) · [SDL_surface.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de48f9552a146265).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurfaceUnchecked](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceUnchecked) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ClearSurface`](../../docs/core_catalog/bindings/image.lm2#L75608)

  Clear a surface with a specific color, with floating point precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearSurface`](../../docs/core_catalog/bindings/image.lm2#L75608):**

  ```lm2
  image\sdl\ClearSurface(input_surface input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2687)

  Source: [SDL_surface.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1252) · [SDL_surface.h:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1273)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85c9bef8f650e14b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearSurface](https://wiki.libsdl.org/SDL3/SDL_ClearSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\FlipSurface`](../../docs/core_catalog/bindings/image.lm2#L75447)

  Flip a surface vertically or horizontally.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlipSurface`](../../docs/core_catalog/bindings/image.lm2#L75447):**

  ```lm2
  image\sdl\FlipSurface(input_surface input_flip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1839)

  Source: [SDL_surface.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1006) · [SDL_surface.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1019)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbdb65bfaabc7fe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlipSurface](https://wiki.libsdl.org/SDL3/SDL_FlipSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RotateSurface`](../../docs/core_catalog/bindings/image.lm2#L75588)

  Return a copy of a surface rotated clockwise a number of degrees.

  **Result:** a rotated copy of the surface or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_RotateSurface`](../../docs/core_catalog/bindings/image.lm2#L75588):**

  ```lm2
  image\sdl\RotateSurface(input_surface input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:2181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2181)

  Source: [SDL_surface.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1021) · [SDL_surface.h:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff34f7f20e896699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RotateSurface](https://wiki.libsdl.org/SDL3/SDL_RotateSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/bindings/image.lm2#L2563)

  **Call shape [`cp_flip_image_horizontal`](../../docs/core_catalog/bindings/image.lm2#L2563):**

  ```lm2
  image\cute_png\cp_flip_image_horizontal(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_png.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1359)

  Source: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_87b5c4379f0af786).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_info_copy`](../../docs/core_catalog/bindings/image.lm2#L72242)

  return value is error code (0 means no error)

  **Call shape [`lodepng_info_copy`](../../docs/core_catalog/bindings/image.lm2#L72242):**

  ```lm2
  image\lodepng\lodepng_info_copy(input_dest input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3417)

  Source: [lodepng.h:776](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L776) · [lodepng.h:777](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_bac932605d2c4710).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_info_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)

- [`image\lodepng_state_copy`](../../docs/core_catalog/bindings/image.lm2#L72255)

  return value is error code (0 means no error)

  **Call shape [`lodepng_state_copy`](../../docs/core_catalog/bindings/image.lm2#L72255):**

  ```lm2
  image\lodepng\lodepng_state_copy(input_dest input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:5661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5661)

  Source: [lodepng.h:975](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L975) · [lodepng.h:976](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_75c730d77e3b3d6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_state_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)

- [`image\olivec_fill`](../../docs/core_catalog/bindings/image.lm2#L73665)

  **Upstream usage excerpt:**

  ```c
  {
      angle += 0.25*PI*dt;

      Olivec_Canvas oc = olivec_canvas(pixels, WIDTH, HEIGHT, WIDTH);

      olivec_fill(oc, BACKGROUND_COLOR);
      for (int ix = 0; ix < GRID_COUNT; ++ix) {
          for (int iy = 0; iy < GRID_COUNT; ++iy) {
              for (int iz = 0; iz < GRID_COUNT; ++iz) {
                  float x = ix*GRID_PAD - GRID_SIZE/2;
                  float y = iy*GRID_PAD - GRID_SIZE/2;
                  float z = Z_START + iz*GRID_PAD;

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  **Call shape [`olivec_fill`](../../docs/core_catalog/bindings/image.lm2#L73665):**

  ```lm2
  image\olive\olivec_fill(input_oc input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-554)

  Source: [olive.c:419](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419) · [dots3d.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_df883c9ef71b0a37).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_fill](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419)

- [`image\olivec_sprite_copy`](../../docs/core_catalog/bindings/image.lm2#L73410)

  **Call shape [`olivec_sprite_copy`](../../docs/core_catalog/bindings/image.lm2#L73410):**

  ```lm2
  image\olive\olivec_sprite_copy(input_oc input_x input_y input_w input_h input_sprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-932)

  Source: [olive.c:435](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435) · [olive.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_1a8016188a31f69b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_sprite_copy](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435)

<a id="family-surfaces-access"></a>
### Surface memory access

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface locked for direct pixel access. Pass the same surface to UnlockSurface when pixel access is complete. |

- [`image\LockSurface`](../../docs/core_catalog/bindings/image.lm2#L76389)

  Set up a surface for directly accessing the pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LockSurface`](../../docs/core_catalog/bindings/image.lm2#L76389):**

  ```lm2
  image\sdl\LockSurface(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1729)

  Source: [SDL_surface.c:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1726) · [SDL_surface.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e1c11198c5ed9fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockSurface](https://wiki.libsdl.org/SDL3/SDL_LockSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\UnlockSurface`](../../docs/core_catalog/bindings/image.lm2#L76450)

  Release a surface after directly accessing the pixels.

  **Call shape [`SDL_UnlockSurface`](../../docs/core_catalog/bindings/image.lm2#L76450):**

  ```lm2
  image\sdl\UnlockSurface(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1756)

  Source: [SDL_surface.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1753) · [SDL_surface.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c13ec13e3c50459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockSurface](https://wiki.libsdl.org/SDL3/SDL_UnlockSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-surfaces-settings"></a>
### Surface settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface`, `image` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `blendMode`, `enabled` | Blending mode and whether the selected surface property is enabled. |
| `count` | Storage for the number of returned alternative images. |

- [`image\AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/image.lm2#L76356)

  Add an alternate version of a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/image.lm2#L76356):**

  ```lm2
  image\sdl\AddSurfaceAlternateImage(input_surface input_image)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-464)

  Source: [SDL_surface.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L378) · [SDL_surface.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da59074a3c2d01ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddSurfaceAlternateImage](https://wiki.libsdl.org/SDL3/SDL_AddSurfaceAlternateImage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75784)

  Get the blend mode used for blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75784):**

  ```lm2
  image\sdl\GetSurfaceBlendMode(input_surface input_blendMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-927)

  Source: [SDL_surface.h:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L944) · [SDL_surface.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L958)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6fe5c0bdc520fbe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceBlendMode](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceBlendMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceImages`](../../docs/core_catalog/bindings/image.lm2#L76097)

  Get an array including all versions of a surface.

  **Result:** a NULL terminated array of SDL_Surface pointers or NULL on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetSurfaceImages`](../../docs/core_catalog/bindings/image.lm2#L76097):**

  ```lm2
  image\sdl\GetSurfaceImages(input_surface input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-494)

  Source: [SDL_surface.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L422) · [SDL_surface.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aeba1cf708f9c7a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceImages](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceImages) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceProperties`](../../docs/core_catalog/bindings/image.lm2#L76378)

  Get the properties associated with a surface.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetSurfaceProperties`](../../docs/core_catalog/bindings/image.lm2#L76378):**

  ```lm2
  image\sdl\GetSurfaceProperties(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-295)

  Source: [SDL_surface.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L221) · [SDL_surface.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3ff48f2a9938158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceProperties](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76444)

  Remove all alternate versions of a surface.

  **Call shape [`SDL_RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76444):**

  ```lm2
  image\sdl\RemoveSurfaceAlternateImages(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-592)

  Source: [SDL_surface.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L450) · [SDL_surface.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65f2c0a89ffc67df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveSurfaceAlternateImages](https://wiki.libsdl.org/SDL3/SDL_RemoveSurfaceAlternateImages) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75419)

  Set the blend mode used for blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75419):**

  ```lm2
  image\sdl\SetSurfaceBlendMode(input_surface input_blendMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-879)

  Source: [SDL_surface.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L923) · [SDL_surface.h:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L942)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_adca27232af044f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceBlendMode](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceBlendMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceRLE`](../../docs/core_catalog/bindings/image.lm2#L75740)

  Set the RLE acceleration hint for a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceRLE`](../../docs/core_catalog/bindings/image.lm2#L75740):**

  ```lm2
  image\sdl\SetSurfaceRLE(input_surface input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-608)

  Source: [SDL_surface.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L732) · [SDL_surface.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L752)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c766df9738e9d84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceRLE](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceRLE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76396)

  Return whether a surface has alternate versions available.

  **Result:** true if alternate versions are available or false otherwise.

  **Call shape [`SDL_SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76396):**

  ```lm2
  image\sdl\SurfaceHasAlternateImages(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-485)

  Source: [SDL_surface.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L406) · [SDL_surface.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9aba7463a927f3be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SurfaceHasAlternateImages](https://wiki.libsdl.org/SDL3/SDL_SurfaceHasAlternateImages) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasRLE`](../../docs/core_catalog/bindings/image.lm2#L76410)

  Returns whether the surface is RLE enabled.

  **Result:** true if the surface is RLE enabled, false otherwise.

  **Call shape [`SDL_SurfaceHasRLE`](../../docs/core_catalog/bindings/image.lm2#L76410):**

  ```lm2
  image\sdl\SurfaceHasRLE(input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-628)

  Source: [SDL_surface.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L754) · [SDL_surface.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L768)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88c9b1946c8b541d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SurfaceHasRLE](https://wiki.libsdl.org/SDL3/SDL_SurfaceHasRLE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\njGetImageSize`](../../docs/core_catalog/bindings/image.lm2#L73224)

  njGetImageSize: Returns the size (in bytes) of the image data returned by njGetImage(). If njDecode() failed, the result of njGetImageSize() is undefined.

  **Call shape [`njGetImageSize`](../../docs/core_catalog/bindings/image.lm2#L73224):**

  ```lm2
  image\nanojpeg\njGetImageSize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nanojpeg.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-915)

  Source: [nanojpeg.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L162) · [nanojpeg.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_6f2a7ce8bcc9359a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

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

- [`image\olivec_canvas`](../../docs/core_catalog/bindings/image.lm2#L73736)

  **Upstream usage excerpt:**

  ```c

  Olivec_Canvas vc_render(float dt)
  {
      angle += 0.25*PI*dt;

      Olivec_Canvas oc = olivec_canvas(pixels, WIDTH, HEIGHT, WIDTH);

      olivec_fill(oc, BACKGROUND_COLOR);
      for (int ix = 0; ix < GRID_COUNT; ++ix) {
          for (int iy = 0; iy < GRID_COUNT; ++iy) {
              for (int iz = 0; iz < GRID_COUNT; ++iz) {
                  float x = ix*GRID_PAD - GRID_SIZE/2;
                  float y = iy*GRID_PAD - GRID_SIZE/2;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  **Call shape [`olivec_canvas`](../../docs/core_catalog/bindings/image.lm2#L73736):**

  ```lm2
  image\olive\olivec_canvas(input_pixels input_width input_height input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-469)

  Source: [olive.c:415](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415) · [dots3d.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_4d08bfbc3e4edc02).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_canvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415)

- [`image\olivec_sprite_blend`](../../docs/core_catalog/bindings/image.lm2#L73400)

  **Call shape [`olivec_sprite_blend`](../../docs/core_catalog/bindings/image.lm2#L73400):**

  ```lm2
  image\olive\olivec_sprite_blend(input_oc input_x input_y input_w input_h input_sprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-911)

  Source: [olive.c:434](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434) · [olive.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_53acd31effbfe88a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_sprite_blend](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434)

- [`image\olivec_subcanvas`](../../docs/core_catalog/bindings/image.lm2#L73362)

  **Upstream usage excerpt:**

  ```c
      vc_term_resize_char_canvas(oc.width, oc.height);
  }

  for (size_t y = 0; y < vc_term_scaled_down_height; ++y) {
      for (size_t x = 0; x < vc_term_scaled_down_width; ++x) {
          Olivec_Canvas soc = olivec_subcanvas(oc, x*VC_TERM_SCALE_DOWN_FACTOR, y*VC_TERM_SCALE_DOWN_FACTOR, VC_TERM_SCALE_DOWN_FACTOR, VC_TERM_SCALE_DOWN_FACTOR);
          uint32_t cp = vc_term_compress_pixels_chunk(soc);
          int r = OLIVEC_RED(cp);
          int g = OLIVEC_GREEN(cp);
          int b = OLIVEC_BLUE(cp);
          int a = OLIVEC_ALPHA(cp);
          r = a*r/255;
          g = a*g/255;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`olivec_subcanvas`](../../docs/core_catalog/bindings/image.lm2#L73362):**

  ```lm2
  image\olive\olivec_subcanvas(input_oc input_x input_y input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-517)

  Source: [olive.c:416](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416) · [vc.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/vc.c#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_7b79d42358deb4c8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_subcanvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416)

<a id="family-surfaces-stretch"></a>
### Stretching a surface

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src`, `dst` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `srcrect`, `dstrect` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `scaleMode` | Resize filter used when mapping the source rectangle to the destination. |

- [`image\StretchSurface`](../../docs/core_catalog/bindings/image.lm2#L76082)

  Perform a stretched pixel copy from one surface to another.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StretchSurface`](../../docs/core_catalog/bindings/image.lm2#L76082):**

  ```lm2
  image\sdl\StretchSurface(input_src input_srcrect input_dst input_dstrect input_scaleMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_stretch.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stretch.c&lang=en#line-28)

  Source: [SDL_surface.h:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1477) · [SDL_surface.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e151f02904689d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StretchSurface](https://wiki.libsdl.org/SDL3/SDL_StretchSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\FillSurfaceRect`](../../docs/core_catalog/bindings/image.lm2#L75915)

  Perform a fast fill of a rectangle with a specific color.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FillSurfaceRect`](../../docs/core_catalog/bindings/image.lm2#L75915):**

  ```lm2
  image\sdl\FillSurfaceRect(input_dst input_rect input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_fillrect.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_fillrect.c&lang=en#line-302)

  Source: [SDL_fillrect.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_fillrect.c#L299) · [SDL_surface.h:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5529e806cd22aa69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FillSurfaceRect](https://wiki.libsdl.org/SDL3/SDL_FillSurfaceRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\FillSurfaceRects`](../../docs/core_catalog/bindings/image.lm2#L75958)

  Perform a fast fill of a set of rectangles with a specific color.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FillSurfaceRects`](../../docs/core_catalog/bindings/image.lm2#L75958):**

  ```lm2
  image\sdl\FillSurfaceRects(input_dst input_rects input_count input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_fillrect.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_fillrect.c&lang=en#line-320)

  Source: [SDL_surface.h:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1303) · [SDL_surface.h:1329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7910f2e5528358cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FillSurfaceRects](https://wiki.libsdl.org/SDL3/SDL_FillSurfaceRects) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectAndLineIntersection`](../../docs/core_catalog/bindings/image.lm2#L76321)

  Calculate the intersection of a rectangle and line segment.

  **Result:** true if there is an intersection, false otherwise.

  **Call shape [`SDL_GetRectAndLineIntersection`](../../docs/core_catalog/bindings/image.lm2#L76321):**

  ```lm2
  image\sdl\GetRectAndLineIntersection(input_rect input_X1 input_Y1 input_X2 input_Y2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect_impl.h:313 (SDL_INTERSECTRECTANDLINE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=en#line-313)

  Source: [SDL_rect.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L285) · [SDL_rect.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_277bf1ec1ccd3669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectAndLineIntersection](https://wiki.libsdl.org/SDL3/SDL_GetRectAndLineIntersection) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76190)

  Calculate the intersection of a rectangle and line segment with float precision.

  **Result:** true if there is an intersection, false otherwise.

  **Call shape [`SDL_GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76190):**

  ```lm2
  image\sdl\GetRectAndLineIntersectionFloat(input_rect input_X1 input_Y1 input_X2 input_Y2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_rect.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L499) · [SDL_rect.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384d1eda67b1f478).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectAndLineIntersectionFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectAndLineIntersectionFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectEnclosingPoints`](../../docs/core_catalog/bindings/image.lm2#L76250)

  Calculate a minimal rectangle enclosing a set of points.

  **Result:** true if any points were enclosed or false if all the points were
  outside of the clipping rectangle.

  **Call shape [`SDL_GetRectEnclosingPoints`](../../docs/core_catalog/bindings/image.lm2#L76250):**

  ```lm2
  image\sdl\GetRectEnclosingPoints(input_points input_count input_clip input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect_impl.h:196 (SDL_ENCLOSEPOINTS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=en#line-196)

  Source: [SDL_rect.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L264) · [SDL_rect.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6360442198ab2ea4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectEnclosingPoints](https://wiki.libsdl.org/SDL3/SDL_GetRectEnclosingPoints) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/image.lm2#L76115)

  Calculate a minimal rectangle enclosing a set of points with float precision.

  **Result:** true if any points were enclosed or false if all the points were
  outside of the clipping rectangle.

  **Call shape [`SDL_GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/image.lm2#L76115):**

  ```lm2
  image\sdl\GetRectEnclosingPointsFloat(input_points input_count input_clip input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_rect.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L477) · [SDL_rect.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b496aa033b88de04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectEnclosingPointsFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectEnclosingPointsFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76292)

  Calculate the intersection of two rectangles.

  **Result:** true if there is an intersection, false otherwise.

  **Call shape [`SDL_GetRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76292):**

  ```lm2
  image\sdl\GetRectIntersection(input_A input_B input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect_impl.h:85 (SDL_INTERSECTRECT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=en#line-85)

  Source: [SDL_rect.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L229) · [SDL_rect.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82ef3dccbbe72076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectIntersection](https://wiki.libsdl.org/SDL3/SDL_GetRectIntersection) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76161)

  Calculate the intersection of two rectangles with float precision.

  **Result:** true if there is an intersection, false otherwise.

  **Call shape [`SDL_GetRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76161):**

  ```lm2
  image\sdl\GetRectIntersectionFloat(input_A input_B input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_rect.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L442) · [SDL_rect.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4aa595084225e8f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectIntersectionFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectIntersectionFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectUnion`](../../docs/core_catalog/bindings/image.lm2#L76301)

  Calculate the union of two rectangles.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRectUnion`](../../docs/core_catalog/bindings/image.lm2#L76301):**

  ```lm2
  image\sdl\GetRectUnion(input_A input_B input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect_impl.h:137 (SDL_UNIONRECT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=en#line-137)

  Source: [SDL_rect.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L248) · [SDL_rect.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8a445521ecacdcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectUnion](https://wiki.libsdl.org/SDL3/SDL_GetRectUnion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectUnionFloat`](../../docs/core_catalog/bindings/image.lm2#L76170)

  Calculate the union of two rectangles with float precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRectUnionFloat`](../../docs/core_catalog/bindings/image.lm2#L76170):**

  ```lm2
  image\sdl\GetRectUnionFloat(input_A input_B input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_rect.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L461) · [SDL_rect.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca570da01f65227f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRectUnionFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectUnionFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75837)

  Get the clipping rectangle for a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75837):**

  ```lm2
  image\sdl\GetSurfaceClipRect(input_surface input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-990)

  Source: [SDL_surface.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L984) · [SDL_surface.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1004)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af34d5eb8e98567b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceClipRect](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceClipRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\HasRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76502)

  Determine whether two rectangles intersect.

  **Result:** true if there is an intersection, false otherwise.

  **Call shape [`SDL_HasRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76502):**

  ```lm2
  image\sdl\HasRectIntersection(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect_impl.h:37 (SDL_HASINTERSECTION)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=en#line-37)

  Source: [SDL_rect.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L212) · [SDL_rect.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5c29ab4ea1ee0b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasRectIntersection](https://wiki.libsdl.org/SDL3/SDL_HasRectIntersection) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\HasRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76464)

  Determine whether two rectangles intersect with float precision.

  **Result:** true if there is an intersection, false otherwise.

  **Call shape [`SDL_HasRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76464):**

  ```lm2
  image\sdl\HasRectIntersectionFloat(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_rect.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L425) · [SDL_rect.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dc8582802856e52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasRectIntersectionFloat](https://wiki.libsdl.org/SDL3/SDL_HasRectIntersectionFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PointInRect`](../../docs/core_catalog/bindings/image.lm2#L76264)

  Determine whether a point resides inside a rectangle.

  **Result:** true if `p` is contained by `r`, false otherwise.

  **Call shape [`SDL_PointInRect`](../../docs/core_catalog/bindings/image.lm2#L76264):**

  ```lm2
  image\sdl\PointInRect(input_p input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-158)

  Source: [SDL_rect.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L137) · [SDL_rect.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20e87a0d37832af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PointInRect](https://wiki.libsdl.org/SDL3/SDL_PointInRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PointInRectFloat`](../../docs/core_catalog/bindings/image.lm2#L76129)

  Determine whether a point resides inside a floating point rectangle.

  **Result:** true if `p` is contained by `r`, false otherwise.

  **Call shape [`SDL_PointInRectFloat`](../../docs/core_catalog/bindings/image.lm2#L76129):**

  ```lm2
  image\sdl\PointInRectFloat(input_p input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-331)

  Source: [SDL_rect.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L310) · [SDL_rect.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b54baadcfa4eb88e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PointInRectFloat](https://wiki.libsdl.org/SDL3/SDL_PointInRectFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectEmpty`](../../docs/core_catalog/bindings/image.lm2#L76526)

  Determine whether a rectangle has no area.

  **Result:** true if the rectangle is "empty", false otherwise.

  **Call shape [`SDL_RectEmpty`](../../docs/core_catalog/bindings/image.lm2#L76526):**

  ```lm2
  image\sdl\RectEmpty(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-182)

  Source: [SDL_rect.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L164) · [SDL_rect.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5158685a8abf0c25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RectEmpty](https://wiki.libsdl.org/SDL3/SDL_RectEmpty) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectEmptyFloat`](../../docs/core_catalog/bindings/image.lm2#L76488)

  Determine whether a floating point rectangle takes no space.

  **Result:** true if the rectangle is "empty", false otherwise.

  **Call shape [`SDL_RectEmptyFloat`](../../docs/core_catalog/bindings/image.lm2#L76488):**

  ```lm2
  image\sdl\RectEmptyFloat(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-355)

  Source: [SDL_rect.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L337) · [SDL_rect.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e4b182a7cf6a03c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RectEmptyFloat](https://wiki.libsdl.org/SDL3/SDL_RectEmptyFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectToFRect`](../../docs/core_catalog/bindings/image.lm2#L76276)

  Convert an SDL_Rect to SDL_FRect

  **Call shape [`SDL_RectToFRect`](../../docs/core_catalog/bindings/image.lm2#L76276):**

  ```lm2
  image\sdl\RectToFRect(input_rect input_frect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-129)

  Source: [SDL_rect.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L118) · [SDL_rect.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfb0453c131512e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RectToFRect](https://wiki.libsdl.org/SDL3/SDL_RectToFRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectsEqual`](../../docs/core_catalog/bindings/image.lm2#L76515)

  Determine whether two rectangles are equal.

  **Result:** true if the rectangles are equal, false otherwise.

  **Call shape [`SDL_RectsEqual`](../../docs/core_catalog/bindings/image.lm2#L76515):**

  ```lm2
  image\sdl\RectsEqual(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-206)

  Source: [SDL_rect.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L187) · [SDL_rect.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8cb12d90c5337b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RectsEqual](https://wiki.libsdl.org/SDL3/SDL_RectsEqual) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectsEqualEpsilon`](../../docs/core_catalog/bindings/image.lm2#L76145)

  Determine whether two floating point rectangles are equal, within some given epsilon.

  **Result:** true if the rectangles are equal, false otherwise.

  **Call shape [`SDL_RectsEqualEpsilon`](../../docs/core_catalog/bindings/image.lm2#L76145):**

  ```lm2
  image\sdl\RectsEqualEpsilon(input_a input_b input_epsilon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-385)

  Source: [SDL_rect.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L360) · [SDL_rect.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1495063b837d3d73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RectsEqualEpsilon](https://wiki.libsdl.org/SDL3/SDL_RectsEqualEpsilon) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectsEqualFloat`](../../docs/core_catalog/bindings/image.lm2#L76477)

  Determine whether two floating point rectangles are equal, within a default epsilon.

  **Result:** true if the rectangles are equal, false otherwise.

  **Call shape [`SDL_RectsEqualFloat`](../../docs/core_catalog/bindings/image.lm2#L76477):**

  ```lm2
  image\sdl\RectsEqualFloat(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_rect.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=en#line-420)

  Source: [SDL_rect.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L395) · [SDL_rect.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9ddef1d318fb82d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RectsEqualFloat](https://wiki.libsdl.org/SDL3/SDL_RectsEqualFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75898)

  Set the clipping rectangle for a surface.

  **Result:** true if the rectangle intersects the surface, otherwise false and
  blits will be completely clipped.

  **Call shape [`SDL_SetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75898):**

  ```lm2
  image\sdl\SetSurfaceClipRect(input_surface input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-967)

  Source: [SDL_surface.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L960) · [SDL_surface.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52532f219bda340f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceClipRect](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceClipRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\olivec_normalize_rect`](../../docs/core_catalog/bindings/image.lm2#L73720)

  The point of this function is to produce two ranges x1..x2 and y1..y2 that are guaranteed to be safe to iterate over the canvas of size pixels_width by pixels_height without any boundary checks.

  **Call shape [`olivec_normalize_rect`](../../docs/core_catalog/bindings/image.lm2#L73720):**

  ```lm2
  image\olive\olivec_normalize_rect(input_x input_y input_w input_h input_canvas_width input_canvas_height input_nr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-480)

  Source: [olive.c:449](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L449) · [olive.c:461](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_40b10d4f82dc2b17).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_normalize_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)

- [`image\olivec_rect`](../../docs/core_catalog/bindings/image.lm2#L73637)

  **Call shape [`olivec_rect`](../../docs/core_catalog/bindings/image.lm2#L73637):**

  ```lm2
  image\olive\olivec_rect(input_oc input_x input_y input_w input_h input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-563)

  Source: [olive.c:420](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420) · [olive.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_259a65bacebe7e97).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420)

- [`image\stbrp_pack_rects`](../../docs/core_catalog/bindings/image.lm2#L78948)

  Mostly for internal use, but this is the maximum supported coordinate value.

  **Call shape [`stbrp_pack_rects`](../../docs/core_catalog/bindings/image.lm2#L78948):**

  ```lm2
  image\stb\stbrp_pack_rects(input_context input_rects input_num_rects)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [stb_rect_pack.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-547) · [stb_truetype.h:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4043)

  Source: [stb_rect_pack.h:89](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L89) · [stb_rect_pack.h:91](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_7089a08a9068cff7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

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

- [`image\olivec_circle`](../../docs/core_catalog/bindings/image.lm2#L73654)

  **Upstream usage excerpt:**

  ```c

              uint32_t r = ix*255/GRID_COUNT;
              uint32_t g = iy*255/GRID_COUNT;
              uint32_t b = iz*255/GRID_COUNT;
              uint32_t color = 0xFF000000 | (r<<(0*8)) | (g<<(1*8)) | (b<<(2*8));
              olivec_circle(oc, (x + 1)/2*WIDTH, (y + 1)/2*HEIGHT, CIRCLE_RADIUS, color);
          }
      }
  }

  size_t size = 8;
  olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  **Call shape [`olivec_circle`](../../docs/core_catalog/bindings/image.lm2#L73654):**

  ```lm2
  image\olive\olivec_circle(input_oc input_cx input_cy input_r input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-612)

  Source: [olive.c:422](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422) · [dots3d.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_34da2eadac15f32b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_circle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422)

- [`image\olivec_ellipse`](../../docs/core_catalog/bindings/image.lm2#L73600)

  **Call shape [`olivec_ellipse`](../../docs/core_catalog/bindings/image.lm2#L73600):**

  ```lm2
  image\olive\olivec_ellipse(input_oc input_cx input_cy input_rx input_ry input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-592)

  Source: [olive.c:423](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423) · [olive.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_5066820c9d23df8b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_ellipse](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423)

- [`image\olivec_line`](../../docs/core_catalog/bindings/image.lm2#L73619)

  TODO: lines with different thiccness

  **Call shape [`olivec_line`](../../docs/core_catalog/bindings/image.lm2#L73619):**

  ```lm2
  image\olive\olivec_line(input_oc input_x1 input_y1 input_x2 input_y2 input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-644)

  Source: [olive.c:643](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L643) · [olive.c:424](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_f122704adca9e1c9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_line](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425)

- [`image\olivec_normalize_triangle`](../../docs/core_catalog/bindings/image.lm2#L73780)

  **Call shape [`olivec_normalize_triangle`](../../docs/core_catalog/bindings/image.lm2#L73780):**

  ```lm2
  image\olive\olivec_normalize_triangle(input_width input_height input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_lx input_hx input_ly input_hy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-757)

  Source: [olive.c:426](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426) · [olive.c:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_c48b262c45308fc4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_normalize_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426)

- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73381)

  TODO: olivec_pixel_bilinear does not check for out-of-bounds But maybe it shouldn't. Maybe it's a responsibility of the caller of the function.

  **Call shape [`olivec_pixel_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73381):**

  ```lm2
  image\olive\olivec_pixel_bilinear(input_sprite input_nx input_ny input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-957)

  Source: [olive.c:955](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L955) · [olive.c:437](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_4722bec7f1f36495).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_pixel_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)

- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73420)

  **Call shape [`olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73420):**

  ```lm2
  image\olive\olivec_sprite_copy_bilinear(input_oc input_x input_y input_w input_h input_sprite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-997)

  Source: [olive.c:436](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436) · [olive.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_d78e2fb7afe62b67).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_sprite_copy_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436)

- [`image\olivec_triangle`](../../docs/core_catalog/bindings/image.lm2#L73533)

  TODO: AA for triangle

  **Call shape [`olivec_triangle`](../../docs/core_catalog/bindings/image.lm2#L73533):**

  ```lm2
  image\olive\olivec_triangle(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-876)

  Source: [olive.c:875](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L875) · [olive.c:428](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_ef98a55772782ac9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)

- [`image\olivec_triangle3c`](../../docs/core_catalog/bindings/image.lm2#L73560)

  **Upstream usage excerpt:**

  ```c
      float x2 = WIDTH/8, y2 = HEIGHT/2;
      float x3 = WIDTH*7/8, y3 = HEIGHT*7/8;
      rotate_point(&x1, &y1);
      rotate_point(&x2, &y2);
      rotate_point(&x3, &y3);
      olivec_triangle3c(oc, x1, y1, x2, y2, x3, y3, 0xFF2020FF, 0xFF20FF20, 0xFFFF2020);
  }

  // Circle
  {
      float x = circle_x + circle_dx*dt;
      if (x - CIRCLE_RADIUS < 0 || x + CIRCLE_RADIUS >= WIDTH) {
          circle_dx *= -1;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  **Call shape [`olivec_triangle3c`](../../docs/core_catalog/bindings/image.lm2#L73560):**

  ```lm2
  image\olive\olivec_triangle3c(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_c1 input_c2 input_c3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-784)

  Source: [olive.c:429](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429) · [triangle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_67b1a70f34528390).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3c](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429)

- [`image\olivec_triangle3uv`](../../docs/core_catalog/bindings/image.lm2#L73488)

  **Call shape [`olivec_triangle3uv`](../../docs/core_catalog/bindings/image.lm2#L73488):**

  ```lm2
  image\olive\olivec_triangle3uv(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-816)

  Source: [olive.c:431](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431) · [olive.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_a3daab9f275e26b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3uv](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431)

- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73509)

  **Call shape [`olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73509):**

  ```lm2
  image\olive\olivec_triangle3uv_bilinear(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-843)

  Source: [olive.c:432](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432) · [olive.c:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_1cf1fd9093b0bd61).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3uv_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432)

- [`image\olivec_triangle3z`](../../docs/core_catalog/bindings/image.lm2#L73447)

  **Upstream usage excerpt:**

  ```c

      Vector2 p1 = project_2d_scr(project_3d_2d(v1));
      Vector2 p2 = project_2d_scr(project_3d_2d(v2));
      Vector2 p3 = project_2d_scr(project_3d_2d(v3));

      olivec_triangle3z(zb1, p1.x, p1.y, p2.x, p2.y, p3.x, p3.y, 1.0f/v1.z, 1.0f/v2.z, 1.0f/v3.z);
      olivec_triangle3c(oc1, p1.x, p1.y, p2.x, p2.y, p3.x, p3.y, 0xFF1818FF, 0xFF18FF18, 0xFFFF1818);
  }

  Olivec_Canvas oc2 = olivec_canvas(pixels2, WIDTH, HEIGHT, WIDTH);
  olivec_fill(oc2, 0xFF181818);
  Olivec_Canvas zb2 = olivec_canvas((uint32_t*)zbuffer2, WIDTH, HEIGHT, WIDTH);
  olivec_fill(zb2, 0);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  **Call shape [`olivec_triangle3z`](../../docs/core_catalog/bindings/image.lm2#L73447):**

  ```lm2
  image\olive\olivec_triangle3z(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_z1 input_z2 input_z3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-800)

  Source: [olive.c:430](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430) · [triangle3d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_e6b34a0c406fae41).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3z](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430)

<a id="family-geometry-points"></a>
### Coordinate checks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc`, `x`, `y` | Canvas and tested point for olivec_in_bounds. |
| `mm`, `bounds` | Voxel mesh builder and the output `bounds[2][3]` bounds array. |

- [`image\olivec_in_bounds`](../../docs/core_catalog/bindings/image.lm2#L73344)

  **Call shape [`olivec_in_bounds`](../../docs/core_catalog/bindings/image.lm2#L73344):**

  ```lm2
  image\olive\olivec_in_bounds(input_oc input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-638)

  Source: [olive.c:417](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417) · [olive.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_72a92ba9e6bc5650).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_in_bounds](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417)

- [`image\stbvox_get_bounds`](../../docs/core_catalog/bindings/image.lm2#L79252)

  Sets the global coordinates for this chunk, such that (0,0,0) relative coordinates will be at (x,y,z) in global coordinates.

  **Call shape [`stbvox_get_bounds`](../../docs/core_catalog/bindings/image.lm2#L79252):**

  ```lm2
  image\stb\stbvox_get_bounds(input_mm input_bounds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_voxel_render.h:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3619)

  Source: [stb_voxel_render.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L481) · [stb_voxel_render.h:484](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cb83e165e06122e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="example-capi_72a92ba9e6bc5650"></a>
#### Call template: `image\olivec_in_bounds`

The last valid coordinate (1,2) is inside a 2 by 3 canvas.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        image\olive\Olivec_Canvas: oc
        int: x
        int: y
        return: native_bool
        run:
            return: image\olivec_in_bounds(oc x y)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `oc` | By-value Olivec_Canvas for a live 2x3 pixel buffer with a valid stride; admit its native struct layout. |
| `x` | `1` — Horizontal pixel coordinate. |
| `y` | `2` — Vertical pixel coordinate. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_olive.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/graphics_olive.help.lm2#L71)

Test execution status: `NOT_RUN`.

<a id="family-geometry-packing"></a>
### Rectangle-packing setup

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `context`, `nodes`, `num_nodes` | Packing context, working node array and available node count. Keep the array alive during packing. |
| `width`, `height` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `allow_out_of_mem`, `heuristic` | Whether node exhaustion is allowed and which placement heuristic to use. |

- [`image\stbrp_init_target`](../../docs/core_catalog/bindings/image.lm2#L78933)

  **Call shape [`stbrp_init_target`](../../docs/core_catalog/bindings/image.lm2#L78933):**

  ```lm2
  image\stb\stbrp_init_target(input_context input_width input_height input_nodes input_num_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [stb_rect_pack.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-262) · [stb_truetype.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4032)

  Source: [stb_rect_pack.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L131) · [stb_rect_pack.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8ef482fd5e940770).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/image.lm2#L78904)

  Initialize a rectangle packer to: pack a rectangle that is 'width' by 'height' in dimensions using temporary storage provided by the array 'nodes', which is 'num_nodes' long

  **Call shape [`stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/image.lm2#L78904):**

  ```lm2
  image\stb\stbrp_setup_allow_out_of_mem(input_context input_allow_out_of_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_rect_pack.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-242)

  Source: [stb_rect_pack.h:132](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L132) · [stb_rect_pack.h:152](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cc91fb9034ef88a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/bindings/image.lm2#L78916)

  Optionally call this function after init but before doing any packing to change the handling of the out-of-temp-memory scenario, described above. If you call init again, this will be reset to the default (false).

  **Call shape [`stbrp_setup_heuristic`](../../docs/core_catalog/bindings/image.lm2#L78916):**

  ```lm2
  image\stb\stbrp_setup_heuristic(input_context input_heuristic)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_rect_pack.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-230)

  Source: [stb_rect_pack.h:153](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L153) · [stb_rect_pack.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_00aefcbf38860088).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="family-geometry-barycentric"></a>
### Barycentric coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `xp`, `yp` | Triangle vertices and the tested point. |
| `u1`, `u2`, `det` | Output barycentric numerators and determinant. Divide by det to obtain normalized coordinates. |

- [`image\olivec_barycentric`](../../docs/core_catalog/bindings/image.lm2#L73696)

  NOTE: we imply u3 = det - u1 - u2

  **Call shape [`olivec_barycentric`](../../docs/core_catalog/bindings/image.lm2#L73696):**

  ```lm2
  image\olive\olivec_barycentric(input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_xp input_yp input_u1 input_u2 input_det)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [olive.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-744)

  Source: [olive.c:743](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L743) · [olive.c:427](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_c8ba4b084c05d9cb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_barycentric](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)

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

- [`image\stbir_build_samplers`](../../docs/core_catalog/bindings/image.lm2#L79578)

  ===============================================================

  **Call shape [`stbir_build_samplers`](../../docs/core_catalog/bindings/image.lm2#L79578):**

  ```lm2
  image\stb\stbir_build_samplers(input_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10019)

  Source: [stb_image_resize2.h:746](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L746) · [stb_image_resize2.h:757](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L757)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3af6b0963c29cc16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/image.lm2#L78037)

  =============================================================== Use these functions for multithreading. 1) You call stbir_build_samplers_with_splits first on the main thread 2) Then stbir_resize_extended_split on each thread 3) stbir_free_samplers when done on the main thread --------------------------------

  **Call shape [`stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/image.lm2#L78037):**

  ```lm2
  image\stb\stbir_build_samplers_with_splits(input_resize input_try_splits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10003)

  Source: [stb_image_resize2.h:768](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L768) · [stb_image_resize2.h:781](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0153428a8ff2c4e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_free_samplers`](../../docs/core_catalog/bindings/image.lm2#L79592)

  You MUST call this, if you call stbir_build_samplers or stbir_build_samplers_with_splits

  **Call shape [`stbir_free_samplers`](../../docs/core_catalog/bindings/image.lm2#L79592):**

  ```lm2
  image\stb\stbir_free_samplers(input_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9993)

  Source: [stb_image_resize2.h:759](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L759) · [stb_image_resize2.h:760](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4aef9a118ed58a70).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_init`](../../docs/core_catalog/bindings/image.lm2#L77994)

  extended complexity api

  **Call shape [`stbir_resize_init`](../../docs/core_catalog/bindings/image.lm2#L77994):**

  ```lm2
  image\stb\stbir_resize_init(input_resize input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9731)

  Source: [stb_image_resize2.h:684](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L684) · [stb_image_resize2.h:688](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1fe61da615a9aed5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/image.lm2#L78011)

  **Call shape [`stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/image.lm2#L78011):**

  ```lm2
  image\stb\stbir_set_buffer_ptrs(input_resize input_input_pixels input_input_stride_in_bytes input_output_pixels input_output_stride_in_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9777)

  Source: [stb_image_resize2.h:700](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L700)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_08200c0bdf2b84ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_datatypes`](../../docs/core_catalog/bindings/image.lm2#L78159)

  **Call shape [`stbir_set_datatypes`](../../docs/core_catalog/bindings/image.lm2#L78159):**

  ```lm2
  image\stb\stbir_set_datatypes(input_resize input_input_type input_output_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9750)

  Source: [stb_image_resize2.h:697](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L697) · [stb_image_resize2.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a51dff097f65b289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_edgemodes`](../../docs/core_catalog/bindings/image.lm2#L78173)

  **Call shape [`stbir_set_edgemodes`](../../docs/core_catalog/bindings/image.lm2#L78173):**

  ```lm2
  image\stb\stbir_set_edgemodes(input_resize input_horizontal_edge input_vertical_edge)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9788)

  Source: [stb_image_resize2.h:710](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L710) · [stb_image_resize2.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a507970306830b55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78133)

  Old version of the filter callbacks (for backwards compatibility) - please use stbir_set_filter_callbacks_new for new code.

  **Call shape [`stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78133):**

  ```lm2
  image\stb\stbir_set_filter_callbacks(input_resize input_horizontal_filter input_horizontal_support input_vertical_filter input_vertical_support)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9824)

  Source: [stb_image_resize2.h:734](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L734) · [stb_image_resize2.h:735](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_807d4f994d675e39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/image.lm2#L78113)

  **Call shape [`stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/image.lm2#L78113):**

  ```lm2
  image\stb\stbir_set_filter_callbacks_new(input_resize input_horizontal_filter input_horizontal_support input_horizontal_radius input_vertical_filter input_vertical_support input_vertical_radius)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9804)

  Source: [stb_image_resize2.h:732](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L732) · [stb_image_resize2.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_dcf819341bbba78a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_filters`](../../docs/core_catalog/bindings/image.lm2#L78187)

  **Call shape [`stbir_set_filters`](../../docs/core_catalog/bindings/image.lm2#L78187):**

  ```lm2
  image\stb\stbir_set_filters(input_resize input_horizontal_filter input_vertical_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9796)

  Source: [stb_image_resize2.h:712](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L712) · [stb_image_resize2.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d5f73500c85f6c54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_input_subrect`](../../docs/core_catalog/bindings/image.lm2#L78219)

  **Call shape [`stbir_set_input_subrect`](../../docs/core_catalog/bindings/image.lm2#L78219):**

  ```lm2
  image\stb\stbir_set_input_subrect(input_resize input_s0 input_t0 input_s1 input_t1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9856)

  Source: [stb_image_resize2.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L738) · [stb_image_resize2.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a8fd8a9c6520e220).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/image.lm2#L78023)

  **Call shape [`stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/image.lm2#L78023):**

  ```lm2
  image\stb\stbir_set_non_pm_alpha_speed_over_quality(input_resize input_non_pma_alpha_speed_over_quality)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9849)

  Source: [stb_image_resize2.h:745](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L745) · [stb_image_resize2.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_763d5770bb2dd361).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78071)

  **Call shape [`stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78071):**

  ```lm2
  image\stb\stbir_set_output_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9876)

  Source: [stb_image_resize2.h:739](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L739) · [stb_image_resize2.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4aeb4be2ab780d7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78146)

  **Call shape [`stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78146):**

  ```lm2
  image\stb\stbir_set_pixel_callbacks(input_resize input_input_cb input_output_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9758)

  Source: [stb_image_resize2.h:698](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L698) · [stb_image_resize2.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9be0ea0f30ac903e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/image.lm2#L78201)

  **Call shape [`stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/image.lm2#L78201):**

  ```lm2
  image\stb\stbir_set_pixel_layouts(input_resize input_input_pixel_layout input_output_pixel_layout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9840)

  Source: [stb_image_resize2.h:709](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L709) · [stb_image_resize2.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f73351b628826de0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78080)

  **Call shape [`stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78080):**

  ```lm2
  image\stb\stbir_set_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9891)

  Source: [stb_image_resize2.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L737) · [stb_image_resize2.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_99465efdbabc57e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_set_user_data`](../../docs/core_catalog/bindings/image.lm2#L78091)

  **Call shape [`stbir_set_user_data`](../../docs/core_catalog/bindings/image.lm2#L78091):**

  ```lm2
  image\stb\stbir_set_user_data(input_resize input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:9770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9770)

  Source: [stb_image_resize2.h:699](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cd86b3d562392281).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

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

- [`image\BlitSurfaceScaled`](../../docs/core_catalog/bindings/image.lm2#L76057)

  Perform a scaled blit to a destination surface, which may be of a different format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurfaceScaled`](../../docs/core_catalog/bindings/image.lm2#L76057):**

  ```lm2
  image\sdl\BlitSurfaceScaled(input_src input_srcrect input_dst input_dstrect input_scaleMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1128)

  Source: [SDL_surface.h:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1428) · [SDL_surface.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ba7c50ea4da61fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurfaceScaled](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceScaled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/image.lm2#L75940)

  Perform a scaled and tiled blit to a destination surface, which may be of a different format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/image.lm2#L75940):**

  ```lm2
  image\sdl\BlitSurfaceTiledWithScale(input_src input_srcrect input_scale input_scaleMode input_dst input_dstrect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1469)

  Source: [SDL_surface.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1525) · [SDL_surface.h:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1552)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be0742510a002cdc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurfaceTiledWithScale](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceTiledWithScale) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/image.lm2#L76069)

  Perform low-level surface scaled blitting only.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/image.lm2#L76069):**

  ```lm2
  image\sdl\BlitSurfaceUncheckedScaled(input_src input_srcrect input_dst input_dstrect input_scaleMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-1248)

  Source: [SDL_surface.c:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1244) · [SDL_surface.h:1452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1452)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56598812b15c060a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_BlitSurfaceUncheckedScaled](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceUncheckedScaled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ScaleSurface`](../../docs/core_catalog/bindings/image.lm2#L75626)

  Creates a new surface identical to the existing surface, scaled to the desired size.

  **Result:** a copy of the surface or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_ScaleSurface`](../../docs/core_catalog/bindings/image.lm2#L75626):**

  ```lm2
  image\sdl\ScaleSurface(input_surface input_width input_height input_scaleMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_surface.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2231)

  Source: [SDL_surface.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1071) · [SDL_surface.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db260b444aefaaa8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ScaleSurface](https://wiki.libsdl.org/SDL3/SDL_ScaleSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/image.lm2#L77229)

  **Call shape [`stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/image.lm2#L77229):**

  ```lm2
  image\stb\stbi_hdr_to_ldr_scale(input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1645)

  Source: [stb_image.h:511](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0017123b4dd58aa7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_hdr_to_ldr_scale](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/image.lm2#L77234)

  **Call shape [`stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/image.lm2#L77234):**

  ```lm2
  image\stb\stbi_ldr_to_hdr_scale(input_scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1639)

  Source: [stb_image.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_73d10a9ddf44a605).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_ldr_to_hdr_scale](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

- [`image\stbir_resize`](../../docs/core_catalog/bindings/image.lm2#L77817)

  medium api

  **Call shape [`stbir_resize`](../../docs/core_catalog/bindings/image.lm2#L77817):**

  ```lm2
  image\stb\stbir_resize(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type input_edge input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10186)

  Source: [stb_image_resize2.h:601](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L601) · [stb_image_resize2.h:602](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b014bfb1105a2983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77941)

  use after calling stbir_resize_extended (or stbir_build_samplers or stbir_build_samplers_with_splits)

  **Call shape [`stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77941):**

  ```lm2
  image\stb\stbir_resize_build_profile_info(input_out_info input_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10198)

  Source: [stb_image_resize2.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L875) · [stb_image_resize2.h:876](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1188ed2139a37eec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_extended`](../../docs/core_catalog/bindings/image.lm2#L79583)

  **Call shape [`stbir_resize_extended`](../../docs/core_catalog/bindings/image.lm2#L79583):**

  ```lm2
  image\stb\stbir_resize_extended(input_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10024)

  Source: [stb_image_resize2.h:765](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L765)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e256e4651278c9a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77948)

  use after calling stbir_resize_extended

  **Call shape [`stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77948):**

  ```lm2
  image\stb\stbir_resize_extended_profile_info(input_out_info input_resize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10250)

  Source: [stb_image_resize2.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L878) · [stb_image_resize2.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_815bd6999038b718).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_extended_split`](../../docs/core_catalog/bindings/image.lm2#L78053)

  This function does a split of the resizing (you call this fuction for each split, on multiple threads). A split is a piece of the output resize pixel space.

  **Call shape [`stbir_resize_extended_split`](../../docs/core_catalog/bindings/image.lm2#L78053):**

  ```lm2
  image\stb\stbir_resize_extended_split(input_resize input_split_start input_split_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10062)

  Source: [stb_image_resize2.h:783](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L783) · [stb_image_resize2.h:794](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_03897341e6f0702f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_float_linear`](../../docs/core_catalog/bindings/image.lm2#L77744)

  **Call shape [`stbir_resize_float_linear`](../../docs/core_catalog/bindings/image.lm2#L77744):**

  ```lm2
  image\stb\stbir_resize_float_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10176)

  Source: [stb_image_resize2.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L549) · [stb_image_resize2.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ff6fed144300de9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77964)

  use after calling stbir_resize_extended_split

  **Call shape [`stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77964):**

  ```lm2
  image\stb\stbir_resize_split_profile_info(input_out_info input_resize input_split_start input_split_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10212)

  Source: [stb_image_resize2.h:881](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L881) · [stb_image_resize2.h:882](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L882)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8fb79974020cb91d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/image.lm2#L77770)

  **Call shape [`stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/image.lm2#L77770):**

  ```lm2
  image\stb\stbir_resize_uint8_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10157)

  Source: [stb_image_resize2.h:545](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L545) · [stb_image_resize2.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1819c98f201f7a77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/image.lm2#L77784)

  =============================================================== Simple-complexity API

  **Call shape [`stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/image.lm2#L77784):**

  ```lm2
  image\stb\stbir_resize_uint8_srgb(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image_resize2.h:10166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10166)

  Source: [stb_image_resize2.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L535) · [stb_image_resize2.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3d54da49d518a8c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

[All operator groups](../operators.en.md)
