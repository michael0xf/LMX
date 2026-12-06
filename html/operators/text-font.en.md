# Fonts

Fonts — the stb library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\font`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1565) | Image loading and processing, fonts, geometry and utility containers. |

## Contents

- [Glyphs and metrics](#purpose-glyphs)
- [Rasterization and bitmaps](#purpose-rasterization)
- [Fonts and options](#purpose-font)

<a id="purpose-glyphs"></a>
## Glyphs and metrics

A code point maps to a glyph index in the selected font. Metrics define placement and advance, outlines define geometry, and bitmaps or SDFs provide raster representations.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `codepoint`, `glyph`, `glyph_index`, `font`, `unicode_codepoint`, `fontdata`, `index` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `scale`, `padding` | Rasterization scale/shift, pixel size, padding and oversampling. These settings define the resulting bitmap/SDF geometry. |
| `output`, `width`, `height`, `out_w`, `out_h`, `out_stride`, `xoff`, `yoff` | A raster buffer with dimensions and row stride. In bitmap getters, width/height and xoff/yoff receive size and position relative to the glyph origin. |
| `ix0`, `iy0`, `ix1`, `iy1`, `advanceWidth`, `leftSideBearing`, `ascent`, `descent` | Font/glyph metric, bounding-box, outline or SVG outputs. AdvanceWidth gives pen advance; leftSideBearing is the offset from the pen origin. |

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2030)

  Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system. You must allocate the stbtt_fontinfo yourself, and stbtt_InitFont will fill it out. You don't need to do anything special to free it, because the contents are pure value data with no additional data structures. Returns 0 on failure.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_FindGlyphIndex(info := input_info; unicode_codepoint := input_unicode_codepoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L738) · [stb_truetype.h:749](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_7ce163514c6fa80a).

- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1911)

  frees the bitmap allocated below

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmap(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; codepoint := input_codepoint; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:889](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L889) · [stb_truetype.h:891](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b2fcb8f5df8f3f61).

- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2081)

  same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBox(font := input_font; codepoint := input_codepoint; scale_x := input_scale_x; scale_y := input_scale_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:915](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L915) · [stb_truetype.h:918](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0fa04ae3cf9e49ac).

- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2133)

  get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(font := input_font; codepoint := input_codepoint; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:919](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L919) · [stb_truetype.h:925](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_abc6931c06e702cc).

- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1859)

  allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapSubpixel(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; codepoint := input_codepoint; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:892](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L892) · [stb_truetype.h:900](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_45c81b55e7b4835b).

- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2210)

  an additional amount to add to the 'advance' value between ch1 and ch2

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointBox(info := input_info; codepoint := input_codepoint; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:810](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L810) · [stb_truetype.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9aac3fcb8f60a71b).

- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2245)

  the underline position and thickness as defined in the "post" table

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointHMetrics(info := input_info; codepoint := input_codepoint; advanceWidth := input_advanceWidth; leftSideBearing := input_leftSideBearing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:800](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L800) · [stb_truetype.h:804](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a9204f079e2ed5f9).

- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2176)

  leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointKernAdvance(info := input_info; ch1 := input_ch1; ch2 := input_ch2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:805](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L805) · [stb_truetype.h:809](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_113d407437c1314f).

- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1963)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointSDF(info := input_info; scale := input_scale; codepoint := input_codepoint; padding := input_padding; onedge_value := input_onedge_value; pixel_dist_scale := input_pixel_dist_scale; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:966](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c81c40eb31d4d962).

- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2057)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointSVG(info := input_info; unicode_codepoint := input_unicode_codepoint; svg := input_svg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3307e57ef7bbf927).

- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2302)

  returns non-zero if nothing is drawn for this glyph

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetCodepointShape(info := input_info; unicode_codepoint := input_unicode_codepoint; vertices := input_vertices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:860](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L860) · [stb_truetype.h:862](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9a6724ce88b93923).

- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2431)

  ascent is the coordinate above the baseline the font extends; descent is the coordinate below the baseline the font extends (i.e. it is typically negative) lineGap is the spacing between one row's descent and the next row's ascent... so you should advance the vertical position by "*ascent - *descent + *lineGap" these are expressed in unscaled coordinates, so you must multiply by the scale factor for a given size

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontHMetrics(info := input_info; vertTypoAscender := input_vertTypoAscender; vertTypoDescender := input_vertTypoDescender; vertTypoLineGap := input_vertTypoLineGap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:780](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L780) · [stb_truetype.h:787](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3e5fd449fa1ed91d).

- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2381)

  the bounding box around all possible characters

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontUnderlineMetrics(info := input_info; position := input_position; thickness := input_thickness)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:797](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L797) · [stb_truetype.h:799](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a8c582c985c251ae).

- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2398)

  computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall. This is probably what traditional APIs compute, but I'm not positive.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontVMetrics(info := input_info; ascent := input_ascent; descent := input_descent; lineGap := input_lineGap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:775](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L775) · [stb_truetype.h:779](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b0a4056c7052fe65).

- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2413)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontVMetricsOS2(info := input_info; typoAscent := input_typoAscent; typoDescent := input_typoDescent; typoLineGap := input_typoLineGap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:790](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_013af1b2b2453109).

- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1935)

  same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmap(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; glyph := input_glyph; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:926](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L926) · [stb_truetype.h:931](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fa89d79d6f8641eb).

- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2103)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBox(font := input_font; glyph := input_glyph; scale_x := input_scale_x; scale_y := input_scale_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:936](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_83c3387019b897ff).

- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2159)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(font := input_font; glyph := input_glyph; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:937](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0b33d68b6dea4f41).

- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1886)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapSubpixel(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; glyph := input_glyph; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:932](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0e477a172496d271).

- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2229)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphBox(info := input_info; glyph_index := input_glyph_index; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:818](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92af9fea25f18ebb).

- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2274)

  Gets the bounding box of the visible part of the glyph, in unscaled coordinates

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphHMetrics(info := input_info; glyph_index := input_glyph_index; advanceWidth := input_advanceWidth; leftSideBearing := input_leftSideBearing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:813](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L813) · [stb_truetype.h:815](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_489d9036355a66ef).

- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2189)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphKernAdvance(info := input_info; glyph1 := input_glyph1; glyph2 := input_glyph2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:817](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c72f68e197285ca7).

- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L1991)

  frees the SDF bitmap allocated below

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphSDF(info := input_info; scale := input_scale; glyph := input_glyph; padding := input_padding; onedge_value := input_onedge_value; pixel_dist_scale := input_pixel_dist_scale; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:963](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L963) · [stb_truetype.h:965](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_46c1e3194b691975).

- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2044)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphSVG(info := input_info; gl := input_gl; svg := input_svg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_796693376c813002).

- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2288)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphShape(info := input_info; glyph_index := input_glyph_index; vertices := input_vertices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:863](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9a81821d53cfb931).

- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2259)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetGlyphVMetrics(info := input_info; glyph_index := input_glyph_index; advanceHeight := input_advanceHeight; topSideBearing := input_topSideBearing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:816](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_461d6ab56b748f98).

- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2316)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetKerningTable(info := input_info; table := input_table; table_length := input_table_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:829](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_005b33f77b8b2ad4).

- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L1573)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetKerningTableLength(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:828](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_188da48024c3241a).

- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2555)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetScaledFontVMetrics(fontdata := input_fontdata; index := input_index; size := input_size; ascent := input_ascent; descent := input_descent; lineGap := input_lineGap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:568](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e8233bff2977512d).

- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2015)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_IsGlyphEmpty(info := input_info; glyph_index := input_glyph_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:859](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_734526c0ee35157a).

- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1703)

  the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmap(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; codepoint := input_codepoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:901](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L901) · [stb_truetype.h:904](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_63faa20bd83e533c).

- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1653)

  the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes. Call stbtt_GetCodepointBitmapBox to get the width and height and positioning info for it first.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixel(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; codepoint := input_codepoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:905](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L905) · [stb_truetype.h:910](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_680ed38b98edbeed).

- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L1795)

  same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; oversample_x := input_oversample_x; oversample_y := input_oversample_y; sub_x := input_sub_x; sub_y := input_sub_y; codepoint := input_codepoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:911](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L911) · [stb_truetype.h:914](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a0a81f19afa31936).

- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1725)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmap(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; glyph := input_glyph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:933](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_031a6f26cb84b557).

- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1679)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixel(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; glyph := input_glyph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:934](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a52be9f9ed95f5f4).

- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L1760)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; oversample_x := input_oversample_x; oversample_y := input_oversample_y; sub_x := input_sub_x; sub_y := input_sub_y; glyph := input_glyph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:935](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c082555542385f1f).

- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2722)

  Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackSetSkipMissingCodepoints(spc := input_spc; skip := input_skip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:640](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L640) · [stb_truetype.h:655](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ee76426260126798).

<a id="purpose-rasterization"></a>
## Rasterization and bitmaps

Convert font size to scale, then rasterize individual glyphs or pack a set into an atlas. Packing returns placement coordinates; release allocated bitmaps and SDFs with matching functions.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Rasterization scale/shift, pixel size, padding and oversampling. These settings define the resulting bitmap/SDF geometry. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | A raster buffer with dimensions and row stride. In bitmap getters, width/height and xoff/yoff receive size and position relative to the glyph origin. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Atlas-packing context, character ranges and their count. Rects supplies/receives placement; chardata stores information for later glyph rendering. |

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L2536)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_BakeFontBitmap(data := input_data; offset := input_offset; pixel_height := input_pixel_height; pixels := input_pixels; pw := input_pw; ph := input_ph; first_char := input_first_char; num_chars := input_num_chars; chardata := input_chardata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_31c1b15144c8f4fd).

- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2567)

  fills svg with the character's SVG data. returns data size or 0 if SVG not found.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_FreeBitmap(bitmap := input_bitmap; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:880](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L880) · [stb_truetype.h:888](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_54f6f7d976b3da29).

- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2573)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_FreeSDF(bitmap := input_bitmap; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:962](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b83cb527a23b4f75).

- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1623)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetBakedQuad(chardata := input_chardata; pw := input_pw; ph := input_ph; char_index := input_char_index; xpos := input_xpos; ypos := input_ypos; q := input_q; opengl_fillrule := input_opengl_fillrule)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76c8c0417902bfe2).

- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2476)

  If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph. If skip=0, which is the default, then codepoints without a glyph received the font's "missing character" glyph, typically an empty box by convention.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetPackedQuad(chardata := input_chardata; pw := input_pw; ph := input_ph; char_index := input_char_index; xpos := input_xpos; ypos := input_ypos; q := input_q; align_to_integer := input_align_to_integer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:656](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L656) · [stb_truetype.h:661](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_08a4515e10f25499).

- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2709)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackBegin(spc := input_spc; pixels := input_pixels; width := input_width; height := input_height; stride_in_bytes := input_stride_in_bytes; padding := input_padding; alloc_context := input_alloc_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:592](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe01a7618666fb74).

- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2764)

  Initializes a packing context stored in the passed-in stbtt_pack_context. Future calls using this context will pack characters into the bitmap passed in here: a 1-channel bitmap that is width * height. stride_in_bytes is the distance from one row to the next (or 0 to mean they are packed tightly together). "padding" is the amount of padding to leave between each character (normally you want '1' for bitmaps you'll use as textures with bilinear filtering).

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackEnd(spc := input_spc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L593) · [stb_truetype.h:603](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f5a045ed7289a027).

- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2687)

  Cleans up the packing context and frees all memory.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackFontRange(spc := input_spc; fontdata := input_fontdata; font_index := input_font_index; font_size := input_font_size; first_unicode_char_in_range := input_first_unicode_char_in_range; num_chars_in_range := input_num_chars_in_range; chardata_for_range := input_chardata_for_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:604](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L604) · [stb_truetype.h:608](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c040ced8deb7e132).

- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2664)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackFontRanges(spc := input_spc; fontdata := input_fontdata; font_index := input_font_index; ranges := input_ranges; num_ranges := input_num_ranges)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:633](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_953f8a6f064acbd9).

- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2637)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackFontRangesGatherRects(spc := input_spc; info := input_info; ranges := input_ranges; num_ranges := input_num_ranges; rects := input_rects)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:667](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f1aabfbcccd96c88).

- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2735)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackFontRangesPackRects(spc := input_spc; rects := input_rects; num_rects := input_num_rects)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:668](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8280e185506b6a15).

- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2646)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackFontRangesRenderIntoRects(spc := input_spc; info := input_info; ranges := input_ranges; num_ranges := input_num_ranges; rects := input_rects)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:669](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e594ce634eeed8a3).

- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2751)

  Creates character bitmaps from multiple ranges of characters stored in ranges. This will usually create a better-packed bitmap than multiple calls to stbtt_PackFontRange. Note that you can call this multiple times within a single PackBegin/PackEnd.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_PackSetOversampling(spc := input_spc; h_oversample := input_h_oversample; v_oversample := input_v_oversample)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:634](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L634) · [stb_truetype.h:639](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cf3483946d7657a4).

- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2605)

  rasterize a shape with quadratic beziers into a bitmap

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_Rasterize(result := input_result; flatness_in_pixels := input_flatness_in_pixels; vertices := input_vertices; num_verts := input_num_verts; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; x_off := input_x_off; y_off := input_y_off; invert := input_invert; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:947](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L947) · [stb_truetype.h:948](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fb7dd1bb3b3e8b53).

<a id="purpose-font"></a>
## Fonts and options

A file can contain several fonts. Select an offset and initialize before reading names, global metrics and bounds; retain the original bytes while using the font.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Font-name record identifiers or two strings/lengths to compare. Output_buffer with its capacity receives the font’s default full name in UTF-8. |

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1600)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(s1 := input_s1; len1 := input_len1; s2 := input_s2; len2 := input_len2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:1049](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ba1ec8be22fdecc7).

- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L2494)

  These functions compute a discretized SDF field for a single character, suitable for storing in a single-channel texture, sampling with bilinear filtering, and testing against larger than some threshold to produce scalable fonts. info -- the font scale -- controls the size of the resulting SDF bitmap, same as it would be creating a regular bitmap glyph/codepoint -- the character to generate the SDF for padding -- extra "pixels" around the character which are filled with the distance to the character (not 0), which allows effects like bit outlines onedge_value -- value 0-255 to test the SDF against to reconstruct the character (i.e. the isocontour of the character) pixel_dist_scale -- what value the SDF should increase by when moving one SDF "pixel" away from the edge (on the 0..255 scale) if positive, > onedge_value is inside; if negative, < onedge_value is inside width,height -- output height & width of the SDF bitmap (including padding) xoff,yoff -- output origin of the character return value -- a 2D array of bytes 0..255, width*height in size

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_FindMatchingFont(fontdata := input_fontdata; name := input_name; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:967](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L967) · [stb_truetype.h:1038](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1d388d4ec20cd9ff).

- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2004)

  frees the data allocated above

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_FindSVGDoc(info := input_info; gl := input_gl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L875) · [stb_truetype.h:877](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_34837e5b78113425).

- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2328)

  returns # of vertices and fills *vertices with the pointer to them these are expressed in "unscaled" coordinates

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_FreeShape(info := input_info; vertices := input_vertices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:864](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L864) · [stb_truetype.h:874](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a1664a7c19edeba7).

- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2450)

  analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontBoundingBox(info := input_info; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:791](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L791) · [stb_truetype.h:796](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0f3421ec8b0096aa).

- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2344)

  returns the string (which may be big-endian double byte, e.g. for unicode) and puts the length in bytes in *length.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontNameDefault(font := input_font; output_buffer := input_output_buffer; output_buffer_len := input_output_buffer_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:1054](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1054) · [stb_truetype.h:1061](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b7d3d3b0e0ccc2fa).

- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2366)

  returns 1/0 whether the first string interpreted as utf8 is identical to the second string interpreted as big-endian utf16... useful for strings from next func

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontNameString(font := input_font; length := input_length; platformID := input_platformID; encodingID := input_encodingID; languageID := input_languageID; nameID := input_nameID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:1050](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1050) · [stb_truetype.h:1053](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a7978dd191a94fd7).

- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L2510)

  This function will determine the number of fonts in a font file. TrueType collection (.ttc) files may contain multiple fonts, while TrueType font (.ttf) files only contain one font. The number of fonts can be used for indexing with the previous function where the index is between zero and one less than the total fonts. If an error occurs, -1 is returned.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetFontOffsetForIndex(data := input_data; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:702](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L702) · [stb_truetype.h:708](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a63cb12e8e481b00).

- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1584)

  ///////////////////////////////////////////////////////////////////////////

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_GetNumberOfFonts(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:695](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L695) · [stb_truetype.h:701](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2b0769f198608214).

- [`text\font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2619)

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_InitFont(info := input_info; data := input_data; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_064eb1312e950004).

- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1809)

  computes a scale factor to produce a font whose width is 'pixels' wide. Width is measured as the distance from the left-side-bearing to the right-side-bearing

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_ScaleForMappingEmToPixels(info := input_info; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:771](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L771) · [stb_truetype.h:774](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_24bd89dac92d4325).

- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1818)

  If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions. Returns 0 if the character codepoint is not defined in the font.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelHeight(info := input_info; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:750](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L750) · [stb_truetype.h:762](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_949ec7b55761d7bc).

- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1828)

  computes a scale factor to produce a font whose "height" is 'pixels' tall. Height is measured as the distance from the highest ascender to the lowest descender; in other words, it's equivalent to calling stbtt_GetFontVMetrics and computing: scale = pixels / (ascent - descent) so if you prefer to measure height by the ascent only, use a similar calculation.

  **Call shape:**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelWidth(info := input_info; pixels := input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_truetype.h:763](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L763) · [stb_truetype.h:770](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_424663d9156b1df2).

[All operator groups](../operators.en.md)
