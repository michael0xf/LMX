# Fonts

Fonts — the stb library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text.font`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1678) | Image loading and processing, fonts, geometry and utility containers. |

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

- [`text.font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2006)

  Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system. You must allocate the stbtt_fontinfo yourself, and stbtt_InitFont will fill it out. You don't need to do anything special to free it, because the contents are pure value data with no additional data structures. Returns 0 on failure.

  **Call shape [`stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2006):**

  ```lm2
  text.font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  CHARACTER TO GLYPH-INDEX CONVERSION

  </details>

  **Implementation in header:** [stb_truetype.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1525) · [LMX adapter: text.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1995)

  Source: [stb_truetype.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-738) · [LMX adapter: text.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1995) · [stb_truetype.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-749) · [LMX adapter: text.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_7ce163514c6fa80a).

  <a id="reading-method-capi_7ce163514c6fa80a"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1899)

  frees the bitmap allocated below

  **Call shape [`stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1899):**

  ```lm2
  text.font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3912) · [LMX adapter: text.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1883)

  Source: [stb_truetype.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-889) · [LMX adapter: text.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1883) · [stb_truetype.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-891) · [LMX adapter: text.lm2:1883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1883)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b2fcb8f5df8f3f61).

  <a id="reading-method-capi_b2fcb8f5df8f3f61"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2097)

  same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)

  **Call shape [`stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2097):**

  ```lm2
  text.font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2862) · [LMX adapter: text.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2082)

  Source: [stb_truetype.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-915) · [LMX adapter: text.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2082) · [stb_truetype.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-918) · [LMX adapter: text.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2082)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0fa04ae3cf9e49ac).

  <a id="reading-method-capi_0fa04ae3cf9e49ac"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2057)

  get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)

  **Call shape [`stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2057):**

  ```lm2
  text.font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2857) · [LMX adapter: text.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2038)

  Source: [stb_truetype.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-919) · [LMX adapter: text.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2038) · [stb_truetype.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-925) · [LMX adapter: text.lm2:2038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2038)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_abc6931c06e702cc).

  <a id="reading-method-capi_abc6931c06e702cc"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1857)

  allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.

  **Call shape [`stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1857):**

  ```lm2
  text.font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  xoff/yoff are the offset it pixel space from the glyph origin to the top-left of the bitmap

  </details>

  **Implementation in header:** [stb_truetype.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3897) · [LMX adapter: text.lm2:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1837)

  Source: [stb_truetype.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-892) · [LMX adapter: text.lm2:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1837) · [stb_truetype.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-900) · [LMX adapter: text.lm2:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1837)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_45c81b55e7b4835b).

  <a id="reading-method-capi_45c81b55e7b4835b"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2203)

  an additional amount to add to the 'advance' value between ch1 and ch2

  **Call shape [`stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2203):**

  ```lm2
  text.font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
  ```

  **Implementation in header:** [stb_truetype.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1687) · [LMX adapter: text.lm2:2190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2190)

  Source: [stb_truetype.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-810) · [LMX adapter: text.lm2:2190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2190) · [stb_truetype.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-812) · [LMX adapter: text.lm2:2190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9aac3fcb8f60a71b).

  <a id="reading-method-capi_9aac3fcb8f60a71b"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2158)

  the underline position and thickness as defined in the "post" table

  **Call shape [`stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2158):**

  ```lm2
  text.font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 1 on success (table present), 0 on failure.

  </details>

  **Implementation in header:** [stb_truetype.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2714) · [LMX adapter: text.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2148)

  Source: [stb_truetype.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-800) · [LMX adapter: text.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2148) · [stb_truetype.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-804) · [LMX adapter: text.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a9204f079e2ed5f9).

  <a id="reading-method-capi_a9204f079e2ed5f9"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2131)

  leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates

  **Call shape [`stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2131):**

  ```lm2
  text.font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
  ```

  **Implementation in header:** [stb_truetype.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2707) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120)

  Source: [stb_truetype.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-805) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120) · [stb_truetype.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-809) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_113d407437c1314f).

  <a id="reading-method-capi_113d407437c1314f"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1943)

  **Call shape [`stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1943):**

  ```lm2
  text.font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:4884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4884) · [LMX adapter: text.lm2:1924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1924)

  Source: [stb_truetype.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1924) · [stb_truetype.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1924)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c81c40eb31d4d962).

  <a id="reading-method-capi_c81c40eb31d4d962"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2033)

  **Call shape [`stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2033):**

  ```lm2
  text.font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
  ```

  **Implementation in header:** [stb_truetype.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2824) · [LMX adapter: text.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2024)

  Source: [stb_truetype.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2024) · [stb_truetype.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2024)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3307e57ef7bbf927).

  <a id="reading-method-capi_3307e57ef7bbf927"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2247)

  returns non-zero if nothing is drawn for this glyph

  **Call shape [`stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2247):**

  ```lm2
  text.font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
  ```

  **Implementation in header:** [stb_truetype.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1635) · [LMX adapter: text.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2237)

  Source: [stb_truetype.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-860) · [LMX adapter: text.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2237) · [stb_truetype.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-862) · [LMX adapter: text.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2237)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9a6724ce88b93923).

  <a id="reading-method-capi_9a6724ce88b93923"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2340)

  ascent is the coordinate above the baseline the font extends; descent is the coordinate below the baseline the font extends (i.e. it is typically negative) lineGap is the spacing between one row's descent and the next row's ascent... so you should advance the vertical position by "*ascent - *descent + *lineGap" these are expressed in unscaled coordinates, so you must multiply by the scale factor for a given size

  **Call shape [`stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2340):**

  ```lm2
  text.font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
  ```

  **Implementation in header:** [stb_truetype.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2731) · [LMX adapter: text.lm2:2328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2328)

  Source: [stb_truetype.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-780) · [LMX adapter: text.lm2:2328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2328) · [stb_truetype.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-787) · [LMX adapter: text.lm2:2328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2328)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3e5fd449fa1ed91d).

  <a id="reading-method-capi_3e5fd449fa1ed91d"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2296)

  the bounding box around all possible characters

  **Call shape [`stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2296):**

  ```lm2
  text.font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
  ```

  **Implementation in header:** [stb_truetype.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2757) · [LMX adapter: text.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2287)

  Source: [stb_truetype.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-797) · [LMX adapter: text.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2287) · [stb_truetype.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-799) · [LMX adapter: text.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a8c582c985c251ae).

  <a id="reading-method-capi_a8c582c985c251ae"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2311)

  computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall. This is probably what traditional APIs compute, but I'm not positive.

  **Call shape [`stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2311):**

  ```lm2
  text.font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
  ```

  **Implementation in header:** [stb_truetype.h:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2724) · [LMX adapter: text.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2301)

  Source: [stb_truetype.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-775) · [LMX adapter: text.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2301) · [stb_truetype.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-779) · [LMX adapter: text.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b0a4056c7052fe65).

  <a id="reading-method-capi_b0a4056c7052fe65"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2324)

  **Call shape [`stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2324):**

  ```lm2
  text.font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
  ```

  **Implementation in header:** [stb_truetype.h:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2738) · [LMX adapter: text.lm2:2315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2315)

  Source: [stb_truetype.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-790) · [LMX adapter: text.lm2:2315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_013af1b2b2453109).

  <a id="reading-method-capi_013af1b2b2453109"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1919)

  same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character

  **Call shape [`stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1919):**

  ```lm2
  text.font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the following functions are equivalent to the above functions, but operate
  on glyph indices instead of Unicode codepoints (for efficiency)

  </details>

  **Implementation in header:** [stb_truetype.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3868) · [LMX adapter: text.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1903)

  Source: [stb_truetype.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-926) · [LMX adapter: text.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1903) · [stb_truetype.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-931) · [LMX adapter: text.lm2:1903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1903)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fa89d79d6f8641eb).

  <a id="reading-method-capi_fa89d79d6f8641eb"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2115)

  **Call shape [`stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2115):**

  ```lm2
  text.font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2852) · [LMX adapter: text.lm2:2101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2101)

  Source: [stb_truetype.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2101) · [stb_truetype.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_83c3387019b897ff).

  <a id="reading-method-capi_83c3387019b897ff"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2077)

  **Call shape [`stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2077):**

  ```lm2
  text.font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2834) · [LMX adapter: text.lm2:2061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2061)

  Source: [stb_truetype.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2061) · [stb_truetype.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0b33d68b6dea4f41).

  <a id="reading-method-capi_0b33d68b6dea4f41"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1878)

  **Call shape [`stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1878):**

  ```lm2
  text.font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3828) · [LMX adapter: text.lm2:1861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1861)

  Source: [stb_truetype.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1861) · [stb_truetype.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1861)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0e477a172496d271).

  <a id="reading-method-capi_0e477a172496d271"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2219)

  **Call shape [`stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2219):**

  ```lm2
  text.font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
  ```

  **Implementation in header:** [stb_truetype.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1671) · [LMX adapter: text.lm2:2207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2207)

  Source: [stb_truetype.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2207) · [stb_truetype.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2207)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92af9fea25f18ebb).

  <a id="reading-method-capi_92af9fea25f18ebb"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2185)

  Gets the bounding box of the visible part of the glyph, in unscaled coordinates

  **Call shape [`stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2185):**

  ```lm2
  text.font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
  ```

  **Implementation in header:** [stb_truetype.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2363) · [LMX adapter: text.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2175)

  Source: [stb_truetype.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-813) · [LMX adapter: text.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2175) · [stb_truetype.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-815) · [LMX adapter: text.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_489d9036355a66ef).

  <a id="reading-method-capi_489d9036355a66ef"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2143)

  **Call shape [`stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2143):**

  ```lm2
  text.font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
  ```

  **Implementation in header:** [stb_truetype.h:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2694) · [LMX adapter: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135)

  Source: [stb_truetype.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135) · [stb_truetype.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c72f68e197285ca7).

  <a id="reading-method-capi_c72f68e197285ca7"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L1967)

  frees the SDF bitmap allocated below

  **Call shape [`stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L1967):**

  ```lm2
  text.font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:4692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4692) · [LMX adapter: text.lm2:1947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1947)

  Source: [stb_truetype.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-963) · [LMX adapter: text.lm2:1947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1947) · [stb_truetype.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-965) · [LMX adapter: text.lm2:1947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_46c1e3194b691975).

  <a id="reading-method-capi_46c1e3194b691975"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2020)

  **Call shape [`stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2020):**

  ```lm2
  text.font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
  ```

  **Implementation in header:** [stb_truetype.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2807) · [LMX adapter: text.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2011)

  Source: [stb_truetype.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2011) · [stb_truetype.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2011)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_796693376c813002).

  <a id="reading-method-capi_796693376c813002"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2233)

  **Call shape [`stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2233):**

  ```lm2
  text.font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
  ```

  **Implementation in header:** [stb_truetype.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2355) · [LMX adapter: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224)

  Source: [stb_truetype.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224) · [stb_truetype.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9a81821d53cfb931).

  <a id="reading-method-capi_9a81821d53cfb931"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2171)

  **Call shape [`stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2171):**

  ```lm2
  text.font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
  ```

  **Implementation in header:** [stb_truetype.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2375) · [LMX adapter: text.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2162)

  Source: [stb_truetype.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2162) · [stb_truetype.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_461d6ab56b748f98).

  <a id="reading-method-capi_461d6ab56b748f98"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2370)

  **Call shape [`stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2370):**

  ```lm2
  text.font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
  ```

  **Implementation in header:** [stb_truetype.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2396) · [LMX adapter: text.lm2:2361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2361)

  Source: [stb_truetype.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2361) · [stb_truetype.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2361)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_005b33f77b8b2ad4).

  <a id="reading-method-capi_005b33f77b8b2ad4"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2745)

  **Call shape [`stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2745):**

  ```lm2
  text.font\stb\stbtt_GetKerningTableLength(input_info)
  ```

  <a id="worked-capi_188da48024c3241a"></a>
  **LMX example · `stbtt_GetKerningTableLength`**

  Compare the result of `stbtt_GetKerningTableLength` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := text.font\stb\stbtt_GetKerningTableLength(info)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [stb_truetype.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2381) · [LMX adapter: text.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2740)

  Source: [stb_truetype.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-828) · [LMX adapter: text.lm2:2740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_188da48024c3241a).

  <a id="reading-method-capi_188da48024c3241a"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1755)

  **Call shape [`stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1755):**

  ```lm2
  text.font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
  ```

  **Implementation in header:** [stb_truetype.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4467) · [LMX adapter: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743)

  Source: [stb_truetype.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743) · [stb_truetype.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e8233bff2977512d).

  <a id="reading-method-capi_e8233bff2977512d"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L1991)

  **Call shape [`stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L1991):**

  ```lm2
  text.font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
  ```

  **Implementation in header:** [stb_truetype.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1692) · [LMX adapter: text.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1984)

  Source: [stb_truetype.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-859) · [LMX adapter: text.lm2:1984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1984)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_734526c0ee35157a).

  <a id="reading-method-capi_734526c0ee35157a"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2505)

  the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character

  **Call shape [`stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2505):**

  ```lm2
  text.font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
  ```

  **Implementation in header:** [stb_truetype.h:3917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3917) · [LMX adapter: text.lm2:2489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2489)

  Source: [stb_truetype.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-901) · [LMX adapter: text.lm2:2489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2489) · [stb_truetype.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-904) · [LMX adapter: text.lm2:2489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2489)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_63faa20bd83e533c).

  <a id="reading-method-capi_63faa20bd83e533c"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2463)

  the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes. Call stbtt_GetCodepointBitmapBox to get the width and height and positioning info for it first.

  **Call shape [`stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2463):**

  ```lm2
  text.font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
  ```

  **Implementation in header:** [stb_truetype.h:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3907) · [LMX adapter: text.lm2:2443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2443)

  Source: [stb_truetype.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-905) · [LMX adapter: text.lm2:2443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2443) · [stb_truetype.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-910) · [LMX adapter: text.lm2:2443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2443)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_680ed38b98edbeed).

  <a id="reading-method-capi_680ed38b98edbeed"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2438)

  same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character

  **Call shape [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2438):**

  ```lm2
  text.font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
  ```

  **Implementation in header:** [stb_truetype.h:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3902) · [LMX adapter: text.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2414)

  Source: [stb_truetype.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-911) · [LMX adapter: text.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2414) · [stb_truetype.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-914) · [LMX adapter: text.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2414)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a0a81f19afa31936).

  <a id="reading-method-capi_a0a81f19afa31936"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2524)

  **Call shape [`stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2524):**

  ```lm2
  text.font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
  ```

  **Implementation in header:** [stb_truetype.h:3892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3892) · [LMX adapter: text.lm2:2509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2509)

  Source: [stb_truetype.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2509) · [stb_truetype.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_031a6f26cb84b557).

  <a id="reading-method-capi_031a6f26cb84b557"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2484)

  **Call shape [`stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2484):**

  ```lm2
  text.font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
  ```

  **Implementation in header:** [stb_truetype.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3873) · [LMX adapter: text.lm2:2467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2467)

  Source: [stb_truetype.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2467) · [stb_truetype.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a52be9f9ed95f5f4).

  <a id="reading-method-capi_a52be9f9ed95f5f4"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2410)

  **Call shape [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2410):**

  ```lm2
  text.font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
  ```

  **Implementation in header:** [stb_truetype.h:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4299) · [LMX adapter: text.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2387)

  Source: [stb_truetype.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2387) · [stb_truetype.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c082555542385f1f).

  <a id="reading-method-capi_c082555542385f1f"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2643)

  Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.

  **Call shape [`stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2643):**

  ```lm2
  text.font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the amount of oversampling for all following calls to
  stbtt_PackFontRange(s) or stbtt_PackFontRangesGatherRects for a given
  pack context. The default (no oversampling) is achieved by h_oversample=1
  and v_oversample=1. The total number of pixels required is
  h_oversample*v_oversample larger than the default; for example, 2x2
  oversampling requires 4x the storage of 1x1. For best results, render
  oversampled textures with bilinear filtering. Look at the readme in
  stb/tests/oversample for information about oversampled fonts

  To use with PackFontRangesGather etc., you must set it before calls
  call to PackFontRangesGatherRects.

  </details>

  **Implementation in header:** [stb_truetype.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4120) · [LMX adapter: text.lm2:2635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2635)

  Source: [stb_truetype.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-640) · [LMX adapter: text.lm2:2635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2635) · [stb_truetype.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-655) · [LMX adapter: text.lm2:2635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2635)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ee76426260126798).

  <a id="reading-method-capi_ee76426260126798"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

<a id="purpose-rasterization"></a>
## Rasterization and bitmaps

Convert font size to scale, then rasterize individual glyphs or pack a set into an atlas. Packing returns placement coordinates; release allocated bitmaps and SDFs with matching functions.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Rasterization scale/shift, pixel size, padding and oversampling. These settings define the resulting bitmap/SDF geometry. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | A raster buffer with dimensions and row stride. In bitmap getters, width/height and xoff/yoff receive size and position relative to the glyph origin. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Atlas-packing context, character ranges and their count. Rects supplies/receives placement; chardata stores information for later glyph rendering. |

- [`text.font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1778)

  **Call shape [`stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1778):**

  ```lm2
  text.font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
  ```

  **Implementation in header:** [stb_truetype.h:5179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5179) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760)

  Source: [stb_truetype.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760) · [stb_truetype.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_31c1b15144c8f4fd).

  <a id="reading-method-capi_31c1b15144c8f4fd"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2729)

  fills svg with the character's SVG data. returns data size or 0 if SVG not found.

  **Call shape [`stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2729):**

  ```lm2
  text.font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  BITMAP RENDERING

  </details>

  **Implementation in header:** [stb_truetype.h:3823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3823) · [LMX adapter: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)

  Source: [stb_truetype.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-880) · [LMX adapter: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722) · [stb_truetype.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-888) · [LMX adapter: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_54f6f7d976b3da29).

  <a id="reading-method-capi_54f6f7d976b3da29"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2735)

  **Call shape [`stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2735):**

  ```lm2
  text.font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
  ```

  **Implementation in header:** [stb_truetype.h:4889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4889) · [LMX adapter: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)

  Source: [stb_truetype.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722) · [stb_truetype.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b83cb527a23b4f75).

  <a id="reading-method-capi_b83cb527a23b4f75"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1799)

  **Call shape [`stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1799):**

  ```lm2
  text.font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
  ```

  **Implementation in header:** [stb_truetype.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3974) · [LMX adapter: text.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1783)

  Source: [stb_truetype.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-553) · [LMX adapter: text.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1783) · [stb_truetype.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-554) · [LMX adapter: text.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76c8c0417902bfe2).

  <a id="reading-method-capi_76c8c0417902bfe2"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2548)

  If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph. If skip=0, which is the default, then codepoints without a glyph received the font's "missing character" glyph, typically an empty box by convention.

  **Call shape [`stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2548):**

  ```lm2
  text.font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
  ```

  **Implementation in header:** [stb_truetype.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4480) · [LMX adapter: text.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2529)

  Source: [stb_truetype.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-656) · [LMX adapter: text.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2529) · [stb_truetype.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-661) · [LMX adapter: text.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_08a4515e10f25499).

  <a id="reading-method-capi_08a4515e10f25499"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2702)

  **Call shape [`stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2702):**

  ```lm2
  text.font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
  ```

  **Implementation in header:** [stb_truetype.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4072) · [LMX adapter: text.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2688)

  Source: [stb_truetype.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2688) · [stb_truetype.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe01a7618666fb74).

  <a id="reading-method-capi_fe01a7618666fb74"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2758)

  Initializes a packing context stored in the passed-in stbtt_pack_context. Future calls using this context will pack characters into the bitmap passed in here: a 1-channel bitmap that is width * height. stride_in_bytes is the distance from one row to the next (or 0 to mean they are packed tightly together). "padding" is the amount of padding to leave between each character (normally you want '1' for bitmaps you'll use as textures with bilinear filtering).

  **Call shape [`stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2758):**

  ```lm2
  text.font\stb\stbtt_PackEnd(input_spc)
  ```

  <a id="worked-capi_f5a045ed7289a027"></a>
  **LMX example · `stbtt_PackEnd`**

  Count calls to `stbtt_PackEnd` while processing the next item.

  ```lm2
  if: hasItem
      text.font\stb\stbtt_PackEnd(spc)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0 on failure, 1 on success.

  </details>

  **Implementation in header:** [stb_truetype.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4104) · [LMX adapter: text.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2750)

  Source: [stb_truetype.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-593) · [LMX adapter: text.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2750) · [stb_truetype.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-603) · [LMX adapter: text.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f5a045ed7289a027).

  <a id="reading-method-capi_f5a045ed7289a027"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2612)

  Cleans up the packing context and frees all memory.

  **Call shape [`stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2612):**

  ```lm2
  text.font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
  ```

  **Implementation in header:** [stb_truetype.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4455) · [LMX adapter: text.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2594)

  Source: [stb_truetype.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-604) · [LMX adapter: text.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2594) · [stb_truetype.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-608) · [LMX adapter: text.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c040ced8deb7e132).

  <a id="reading-method-capi_c040ced8deb7e132"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2630)

  **Call shape [`stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2630):**

  ```lm2
  text.font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
  ```

  **Implementation in header:** [stb_truetype.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4419) · [LMX adapter: text.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2617)

  Source: [stb_truetype.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2617) · [stb_truetype.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_953f8a6f064acbd9).

  <a id="reading-method-capi_953f8a6f064acbd9"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2661)

  **Call shape [`stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2661):**

  ```lm2
  text.font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  **Implementation in header:** [stb_truetype.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4264) · [LMX adapter: text.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2648)

  Source: [stb_truetype.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2648) · [stb_truetype.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f1aabfbcccd96c88).

  <a id="reading-method-capi_f1aabfbcccd96c88"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2683)

  **Call shape [`stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2683):**

  ```lm2
  text.font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
  ```

  **Implementation in header:** [stb_truetype.h:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4414) · [LMX adapter: text.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2675)

  Source: [stb_truetype.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2675) · [stb_truetype.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2675)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8280e185506b6a15).

  <a id="reading-method-capi_8280e185506b6a15"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2670)

  **Call shape [`stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2670):**

  ```lm2
  text.font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  **Implementation in header:** [stb_truetype.h:4323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4323) · [LMX adapter: text.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2648)

  Source: [stb_truetype.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2648) · [stb_truetype.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e594ce634eeed8a3).

  <a id="reading-method-capi_e594ce634eeed8a3"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2717)

  Creates character bitmaps from multiple ranges of characters stored in ranges. This will usually create a better-packed bitmap than multiple calls to stbtt_PackFontRange. Note that you can call this multiple times within a single PackBegin/PackEnd.

  **Call shape [`stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2717):**

  ```lm2
  text.font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
  ```

  **Implementation in header:** [stb_truetype.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4110) · [LMX adapter: text.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2707)

  Source: [stb_truetype.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-634) · [LMX adapter: text.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2707) · [stb_truetype.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-639) · [LMX adapter: text.lm2:2707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2707)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cf3483946d7657a4).

  <a id="reading-method-capi_cf3483946d7657a4"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2575)

  rasterize a shape with quadratic beziers into a bitmap

  **Call shape [`stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2575):**

  ```lm2
  text.font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
  ```

  **Implementation in header:** [stb_truetype.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3810) · [LMX adapter: text.lm2:2553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2553)

  Source: [stb_truetype.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-947) · [LMX adapter: text.lm2:2553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2553) · [stb_truetype.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-948) · [LMX adapter: text.lm2:2553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2553)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fb7dd1bb3b3e8b53).

  <a id="reading-method-capi_fb7dd1bb3b3e8b53"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

<a id="purpose-font"></a>
## Fonts and options

A file can contain several fonts. Select an offset and initialize before reading names, global metrics and bounds; retain the original bytes while using the font.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Font-name record identifiers or two strings/lengths to compare. Output_buffer with its capacity receives the font’s default full name in UTF-8. |

- [`text.font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1704)

  **Call shape [`stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1704):**

  ```lm2
  text.font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
  ```

  **Implementation in header:** [stb_truetype.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5206) · [LMX adapter: text.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1693)

  Source: [stb_truetype.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1693) · [stb_truetype.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ba1ec8be22fdecc7).

  <a id="reading-method-capi_ba1ec8be22fdecc7"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1722)

  These functions compute a discretized SDF field for a single character, suitable for storing in a single-channel texture, sampling with bilinear filtering, and testing against larger than some threshold to produce scalable fonts. info -- the font scale -- controls the size of the resulting SDF bitmap, same as it would be creating a regular bitmap glyph/codepoint -- the character to generate the SDF for padding -- extra "pixels" around the character which are filled with the distance to the character (not 0), which allows effects like bit outlines onedge_value -- value 0-255 to test the SDF against to reconstruct the character (i.e. the isocontour of the character) pixel_dist_scale -- what value the SDF should increase by when moving one SDF "pixel" away from the edge (on the 0..255 scale) if positive, > onedge_value is inside; if negative, < onedge_value is inside width,height -- output height & width of the SDF bitmap (including padding) xoff,yoff -- output origin of the character return value -- a 2D array of bytes 0..255, width*height in size

  **Call shape [`stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1722):**

  ```lm2
  text.font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These functions compute a discretized SDF field for a single character, suitable for storing in a single-channel texture, sampling with bilinear filtering, and testing against larger than some threshold to produce scalable fonts. info -- the font scale -- controls the size of the resulting SDF bitmap, same as it would be creating a regular bitmap glyph/codepoint -- the character to generate the SDF for padding -- extra "pixels" around the character which are filled with the distance to the character (not 0), which allows effects like bit outlines onedge_value -- value 0-255 to test the SDF against to reconstruct the character (i.e. the isocontour of the character) pixel_dist_scale -- what value the SDF should increase by when moving one SDF "pixel" away from the edge (on the 0..255 scale) if positive, > onedge_value is inside; if negative, < onedge_value is inside width,height -- output height & width of the SDF bitmap (including padding) xoff,yoff -- output origin of the character return value -- a 2D array of bytes 0..255, width*height in size

  pixel_dist_scale & onedge_value are a scale & bias that allows you to make
  optimal use of the limited 0..255 for your application, trading off precision
  and special effects. SDF values outside the range 0..255 are clamped to 0..255.

  Example:
  scale = stbtt_ScaleForPixelHeight(22)
  padding = 5
  onedge_value = 180
  pixel_dist_scale = 180/5.0 = 36.0

  This will create an SDF bitmap in which the character is about 22 pixels
  high but the whole bitmap is about 22+5+5=32 pixels high. To produce a filled
  shape, sample the SDF at each pixel and fill the pixel if the SDF value
  is greater than or equal to 180/255. (You'll actually want to antialias,
  which is beyond the scope of this example.) Additionally, you can compute
  offset outlines (e.g. to stroke the character border inside & outside,
  or only outside). For example, to fill outside the character up to 3 SDF
  pixels, you would compare against (180-36.0*3)/255 = 72/255.

  The above
  choice of variables maps a range from 5 pixels outside the shape to
  2 pixels inside the shape to 0..255; this is intended primarily for apply
  outside effects only (the interior range is needed to allow proper
  antialiasing of the font at *smaller* sizes)

  The function computes the SDF analytically at each SDF pixel, not by e.g.
  building a higher-res bitmap and approximating it. In theory the quality
  should be as high as possible for an SDF of this size & representation, but
  unclear if this is true in practice (perhaps building a higher-res bitmap
  and computing from that can allow drop-out prevention).

  The algorithm has not been optimized at all, so expect it to be slow
  if computing lots of characters or very large sizes.

  ///////////////////////////////////////////////////////////////////////////

  Finding the right font...

  You should really just solve this offline, keep your own tables
  of what font is what, and don't try to get it out of the .ttf file.
  That's because getting it out of the .ttf file is really hard, because
  the names in the file can appear in many possible encodings, in many
  possible languages, and e.g. if you need a case-insensitive comparison,
  the details of that depend on the encoding & language in a complex way
  (actually underspecified in truetype, but also gigantic).

  But you can use the provided functions in two possible ways:
  stbtt_FindMatchingFont() will use *case-sensitive* comparisons on
  unicode-encoded names to try to find the font you want;
  you can run this before calling stbtt_InitFont()

  stbtt_GetFontNameString() lets you get any of the various strings
  from the file yourself and do your own comparisons on them.
  You have to have called stbtt_InitFont() first.

  </details>

  **Implementation in header:** [stb_truetype.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5201) · [LMX adapter: text.lm2:1709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1709)

  Source: [stb_truetype.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-967) · [LMX adapter: text.lm2:1709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1709) · [stb_truetype.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1038) · [LMX adapter: text.lm2:1709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1709)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1d388d4ec20cd9ff).

  <a id="reading-method-capi_1d388d4ec20cd9ff"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L1980)

  frees the data allocated above

  **Call shape [`stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L1980):**

  ```lm2
  text.font\stb\stbtt_FindSVGDoc(input_info input_gl)
  ```

  **Implementation in header:** [stb_truetype.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2790) · [LMX adapter: text.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1972)

  Source: [stb_truetype.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-875) · [LMX adapter: text.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1972) · [stb_truetype.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-877) · [LMX adapter: text.lm2:1972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_34837e5b78113425).

  <a id="reading-method-capi_34837e5b78113425"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2382)

  returns # of vertices and fills *vertices with the pointer to them these are expressed in "unscaled" coordinates

  **Call shape [`stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2382):**

  ```lm2
  text.font\stb\stbtt_FreeShape(input_info input_vertices)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The shape is a series of contours. Each one starts with
  a STBTT_moveto, then consists of a series of mixed
  STBTT_lineto and STBTT_curveto segments. A lineto
  draws a line from previous endpoint to its x,y; a curveto
  draws a quadratic bezier from previous endpoint to
  its x,y, using cx,cy as the bezier control point.

  </details>

  **Implementation in header:** [stb_truetype.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2785) · [LMX adapter: text.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2375)

  Source: [stb_truetype.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-864) · [LMX adapter: text.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2375) · [stb_truetype.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-874) · [LMX adapter: text.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a1664a7c19edeba7).

  <a id="reading-method-capi_a1664a7c19edeba7"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2356)

  analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).

  **Call shape [`stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2356):**

  ```lm2
  text.font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 1 on success (table present), 0 on failure.

  </details>

  **Implementation in header:** [stb_truetype.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2749) · [LMX adapter: text.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2345)

  Source: [stb_truetype.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-791) · [LMX adapter: text.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2345) · [stb_truetype.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-796) · [LMX adapter: text.lm2:2345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2345)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0f3421ec8b0096aa).

  <a id="reading-method-capi_0f3421ec8b0096aa"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2263)

  returns the string (which may be big-endian double byte, e.g. for unicode) and puts the length in bytes in *length.

  **Call shape [`stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2263):**

  ```lm2
  text.font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  some of the values for the IDs are below; for more see the truetype spec:
  https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
  http://www.microsoft.com/typography/otspec/name.htm

  </details>

  **Implementation in header:** [stb_truetype.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5041) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252)

  Source: [stb_truetype.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1054) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252) · [stb_truetype.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1061) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b7d3d3b0e0ccc2fa).

  <a id="reading-method-capi_b7d3d3b0e0ccc2fa"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2282)

  returns 1/0 whether the first string interpreted as utf8 is identical to the second string interpreted as big-endian utf16... useful for strings from next func

  **Call shape [`stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2282):**

  ```lm2
  text.font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
  ```

  **Implementation in header:** [stb_truetype.h:4946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4946) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268)

  Source: [stb_truetype.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1050) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268) · [stb_truetype.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1053) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a7978dd191a94fd7).

  <a id="reading-method-capi_a7978dd191a94fd7"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1738)

  This function will determine the number of fonts in a font file. TrueType collection (.ttc) files may contain multiple fonts, while TrueType font (.ttf) files only contain one font. The number of fonts can be used for indexing with the previous function where the index is between zero and one less than the total fonts. If an error occurs, -1 is returned.

  **Call shape [`stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1738):**

  ```lm2
  text.font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
  ```

  **Implementation in header:** [stb_truetype.h:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5186) · [LMX adapter: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727)

  Source: [stb_truetype.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-702) · [LMX adapter: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727) · [stb_truetype.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-708) · [LMX adapter: text.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a63cb12e8e481b00).

  <a id="reading-method-capi_a63cb12e8e481b00"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1688)

  ///////////////////////////////////////////////////////////////////////////

  **Call shape [`stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1688):**

  ```lm2
  text.font\stb\stbtt_GetNumberOfFonts(input_data)
  ```

  <a id="worked-capi_2b0769f198608214"></a>
  **LMX example · `stbtt_GetNumberOfFonts`**

  Compare the result of `stbtt_GetNumberOfFonts` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := text.font\stb\stbtt_GetNumberOfFonts(data), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  FONT LOADING

  </details>

  **Implementation in header:** [stb_truetype.h:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5191) · [LMX adapter: text.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1682)

  Source: [stb_truetype.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-695) · [LMX adapter: text.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1682) · [stb_truetype.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-701) · [LMX adapter: text.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1682)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2b0769f198608214).

  <a id="reading-method-capi_2b0769f198608214"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2589)

  **Call shape [`stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2589):**

  ```lm2
  text.font\stb\stbtt_InitFont(input_info input_data input_offset)
  ```

  **Implementation in header:** [stb_truetype.h:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5196) · [LMX adapter: text.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2580)

  Source: [stb_truetype.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2580) · [stb_truetype.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_064eb1312e950004).

  <a id="reading-method-capi_064eb1312e950004"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1813)

  computes a scale factor to produce a font whose width is 'pixels' wide. Width is measured as the distance from the left-side-bearing to the right-side-bearing

  **Call shape [`stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1813):**

  ```lm2
  text.font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
  ```

  **Implementation in header:** [stb_truetype.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2779) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804)

  Source: [stb_truetype.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-771) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804) · [stb_truetype.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-774) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_24bd89dac92d4325).

  <a id="reading-method-capi_24bd89dac92d4325"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1822)

  If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions. Returns 0 if the character codepoint is not defined in the font.

  **Call shape [`stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1822):**

  ```lm2
  text.font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  CHARACTER PROPERTIES

  </details>

  **Implementation in header:** [stb_truetype.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2767) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804)

  Source: [stb_truetype.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-750) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804) · [stb_truetype.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-762) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_949ec7b55761d7bc).

  <a id="reading-method-capi_949ec7b55761d7bc"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

- [`text.font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1832)

  computes a scale factor to produce a font whose "height" is 'pixels' tall. Height is measured as the distance from the highest ascender to the lowest descender; in other words, it's equivalent to calling stbtt_GetFontVMetrics and computing: scale = pixels / (ascent - descent) so if you prefer to measure height by the ascent only, use a similar calculation.

  **Call shape [`stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1832):**

  ```lm2
  text.font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
  ```

  **Implementation in header:** [stb_truetype.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2773) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804)

  Source: [stb_truetype.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-763) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804) · [stb_truetype.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-770) · [LMX adapter: text.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1804)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_424663d9156b1df2).

  <a id="reading-method-capi_424663d9156b1df2"></a>

  [Explore: How fonts turn characters into shapes and lines on the screen](../read.html?doc=html/reading/fonts.en.md&lang=en)

[All operator groups](../operators.en.md)
