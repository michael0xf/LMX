# Fonts

Fonts — the stb library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\font`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1696) | Image loading and processing, fonts, geometry and utility containers. |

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

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2059)

  Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system. You must allocate the stbtt_fontinfo yourself, and stbtt_InitFont will fill it out. You don't need to do anything special to free it, because the contents are pure value data with no additional data structures. Returns 0 on failure.

  **Call shape [`stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L2059):**

  ```lm2
  text\font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  CHARACTER TO GLYPH-INDEX CONVERSION

  </details>

  **Implementation in header:** [stb_truetype.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1525) · [LMX adapter: text.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2048)

  Source: [stb_truetype.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-738) · [LMX adapter: text.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2048) · [stb_truetype.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-749) · [LMX adapter: text.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2048)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_7ce163514c6fa80a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:749 (stb: stbtt_FindGlyphIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-749) · [LMX adapter: text.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2048)

- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1940)

  frees the bitmap allocated below

  **Call shape [`stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L1940):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3912) · [LMX adapter: text.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1920)

  Source: [stb_truetype.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-889) · [LMX adapter: text.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1920) · [stb_truetype.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-891) · [LMX adapter: text.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b2fcb8f5df8f3f61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:891 (stb: stbtt_GetCodepointBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-891) · [LMX adapter: text.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1920)

- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2166)

  same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)

  **Call shape [`stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2166):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2862) · [LMX adapter: text.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2147)

  Source: [stb_truetype.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-915) · [LMX adapter: text.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2147) · [stb_truetype.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-918) · [LMX adapter: text.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0fa04ae3cf9e49ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:918 (stb: stbtt_GetCodepointBitmapBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-918) · [LMX adapter: text.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2147)

- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2116)

  get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)

  **Call shape [`stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2116):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2857) · [LMX adapter: text.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2091)

  Source: [stb_truetype.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-919) · [LMX adapter: text.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2091) · [stb_truetype.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-925) · [LMX adapter: text.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2091)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_abc6931c06e702cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:925 (stb: stbtt_GetCodepointBitmapBoxSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-925) · [LMX adapter: text.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2091)

- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1888)

  allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.

  **Call shape [`stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1888):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  xoff/yoff are the offset it pixel space from the glyph origin to the top-left of the bitmap

  </details>

  **Implementation in header:** [stb_truetype.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3897) · [LMX adapter: text.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1862)

  Source: [stb_truetype.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-892) · [LMX adapter: text.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1862) · [stb_truetype.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-900) · [LMX adapter: text.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_45c81b55e7b4835b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:900 (stb: stbtt_GetCodepointBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-900) · [LMX adapter: text.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1862)

- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2284)

  an additional amount to add to the 'advance' value between ch1 and ch2

  **Call shape [`stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L2284):**

  ```lm2
  text\font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
  ```

  **Implementation in header:** [stb_truetype.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1687) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268)

  Source: [stb_truetype.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-810) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268) · [stb_truetype.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-812) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9aac3fcb8f60a71b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:812 (stb: stbtt_GetCodepointBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-812) · [LMX adapter: text.lm2:2268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2268)

- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2234)

  the underline position and thickness as defined in the "post" table

  **Call shape [`stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2234):**

  ```lm2
  text\font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 1 on success (table present), 0 on failure.

  </details>

  **Implementation in header:** [stb_truetype.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2714) · [LMX adapter: text.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2223)

  Source: [stb_truetype.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-800) · [LMX adapter: text.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2223) · [stb_truetype.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-804) · [LMX adapter: text.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a9204f079e2ed5f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:804 (stb: stbtt_GetCodepointHMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-804) · [LMX adapter: text.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2223)

- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2205)

  leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates

  **Call shape [`stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2205):**

  ```lm2
  text\font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
  ```

  **Implementation in header:** [stb_truetype.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2707) · [LMX adapter: text.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2193)

  Source: [stb_truetype.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-805) · [LMX adapter: text.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2193) · [stb_truetype.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-809) · [LMX adapter: text.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_113d407437c1314f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:809 (stb: stbtt_GetCodepointKernAdvance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-809) · [LMX adapter: text.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2193)

- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1992)

  **Call shape [`stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L1992):**

  ```lm2
  text\font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:4884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4884) · [LMX adapter: text.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1969)

  Source: [stb_truetype.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1969) · [stb_truetype.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c81c40eb31d4d962).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:966 (stb: stbtt_GetCodepointSDF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1969)

- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2086)

  **Call shape [`stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L2086):**

  ```lm2
  text\font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
  ```

  **Implementation in header:** [stb_truetype.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2824) · [LMX adapter: text.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2077)

  Source: [stb_truetype.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2077) · [stb_truetype.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2077)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3307e57ef7bbf927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:878 (stb: stbtt_GetCodepointSVG)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2077)

- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2331)

  returns non-zero if nothing is drawn for this glyph

  **Call shape [`stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L2331):**

  ```lm2
  text\font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
  ```

  **Implementation in header:** [stb_truetype.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1635) · [LMX adapter: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321)

  Source: [stb_truetype.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-860) · [LMX adapter: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321) · [stb_truetype.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-862) · [LMX adapter: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9a6724ce88b93923).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:862 (stb: stbtt_GetCodepointShape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-862) · [LMX adapter: text.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321)

- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2434)

  ascent is the coordinate above the baseline the font extends; descent is the coordinate below the baseline the font extends (i.e. it is typically negative) lineGap is the spacing between one row's descent and the next row's ascent... so you should advance the vertical position by "*ascent - *descent + *lineGap" these are expressed in unscaled coordinates, so you must multiply by the scale factor for a given size

  **Call shape [`stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2434):**

  ```lm2
  text\font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
  ```

  **Implementation in header:** [stb_truetype.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2731) · [LMX adapter: text.lm2:2420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2420)

  Source: [stb_truetype.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-780) · [LMX adapter: text.lm2:2420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2420) · [stb_truetype.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-787) · [LMX adapter: text.lm2:2420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3e5fd449fa1ed91d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:787 (stb: stbtt_GetFontHMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-787) · [LMX adapter: text.lm2:2420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2420)

- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2384)

  the bounding box around all possible characters

  **Call shape [`stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L2384):**

  ```lm2
  text\font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
  ```

  **Implementation in header:** [stb_truetype.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2757) · [LMX adapter: text.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2374)

  Source: [stb_truetype.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-797) · [LMX adapter: text.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2374) · [stb_truetype.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-799) · [LMX adapter: text.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a8c582c985c251ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:799 (stb: stbtt_GetFontUnderlineMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-799) · [LMX adapter: text.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2374)

- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2401)

  computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall. This is probably what traditional APIs compute, but I'm not positive.

  **Call shape [`stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2401):**

  ```lm2
  text\font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
  ```

  **Implementation in header:** [stb_truetype.h:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2724) · [LMX adapter: text.lm2:2389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2389)

  Source: [stb_truetype.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-775) · [LMX adapter: text.lm2:2389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2389) · [stb_truetype.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-779) · [LMX adapter: text.lm2:2389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2389)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b0a4056c7052fe65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:779 (stb: stbtt_GetFontVMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-779) · [LMX adapter: text.lm2:2389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2389)

- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2416)

  **Call shape [`stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L2416):**

  ```lm2
  text\font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
  ```

  **Implementation in header:** [stb_truetype.h:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2738) · [LMX adapter: text.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2405)

  Source: [stb_truetype.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-790) · [LMX adapter: text.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_013af1b2b2453109).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:790 (stb: stbtt_GetFontVMetricsOS2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-790) · [LMX adapter: text.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2405)

- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1964)

  same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character

  **Call shape [`stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L1964):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the following functions are equivalent to the above functions, but operate
  on glyph indices instead of Unicode codepoints (for efficiency)

  </details>

  **Implementation in header:** [stb_truetype.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3868) · [LMX adapter: text.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1944)

  Source: [stb_truetype.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-926) · [LMX adapter: text.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1944) · [stb_truetype.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-931) · [LMX adapter: text.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fa89d79d6f8641eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:931 (stb: stbtt_GetGlyphBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-931) · [LMX adapter: text.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1944)

- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2188)

  **Call shape [`stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L2188):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2852) · [LMX adapter: text.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2170)

  Source: [stb_truetype.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2170) · [stb_truetype.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_83c3387019b897ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:936 (stb: stbtt_GetGlyphBitmapBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2170)

- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2142)

  **Call shape [`stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2142):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
  ```

  **Implementation in header:** [stb_truetype.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2834) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120)

  Source: [stb_truetype.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120) · [stb_truetype.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0b33d68b6dea4f41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:937 (stb: stbtt_GetGlyphBitmapBoxSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2120)

- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1915)

  **Call shape [`stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L1915):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3828) · [LMX adapter: text.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1892)

  Source: [stb_truetype.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1892) · [stb_truetype.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1892)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0e477a172496d271).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:932 (stb: stbtt_GetGlyphBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1892)

- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2303)

  **Call shape [`stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L2303):**

  ```lm2
  text\font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
  ```

  **Implementation in header:** [stb_truetype.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1671) · [LMX adapter: text.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2288)

  Source: [stb_truetype.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2288) · [stb_truetype.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92af9fea25f18ebb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:818 (stb: stbtt_GetGlyphBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2288)

- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2263)

  Gets the bounding box of the visible part of the glyph, in unscaled coordinates

  **Call shape [`stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L2263):**

  ```lm2
  text\font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
  ```

  **Implementation in header:** [stb_truetype.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2363) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252)

  Source: [stb_truetype.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-813) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252) · [stb_truetype.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-815) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_489d9036355a66ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:815 (stb: stbtt_GetGlyphHMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-815) · [LMX adapter: text.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2252)

- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2218)

  **Call shape [`stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L2218):**

  ```lm2
  text\font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
  ```

  **Implementation in header:** [stb_truetype.h:2694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2694) · [LMX adapter: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209)

  Source: [stb_truetype.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209) · [stb_truetype.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c72f68e197285ca7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:817 (stb: stbtt_GetGlyphKernAdvance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209)

- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L2020)

  frees the SDF bitmap allocated below

  **Call shape [`stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L2020):**

  ```lm2
  text\font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
  ```

  **Implementation in header:** [stb_truetype.h:4692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4692) · [LMX adapter: text.lm2:1996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1996)

  Source: [stb_truetype.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-963) · [LMX adapter: text.lm2:1996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1996) · [stb_truetype.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-965) · [LMX adapter: text.lm2:1996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_46c1e3194b691975).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:965 (stb: stbtt_GetGlyphSDF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-965) · [LMX adapter: text.lm2:1996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1996)

- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2073)

  **Call shape [`stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L2073):**

  ```lm2
  text\font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
  ```

  **Implementation in header:** [stb_truetype.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2807) · [LMX adapter: text.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2064)

  Source: [stb_truetype.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2064) · [stb_truetype.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2064)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_796693376c813002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:879 (stb: stbtt_GetGlyphSVG)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2064)

- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2317)

  **Call shape [`stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L2317):**

  ```lm2
  text\font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
  ```

  **Implementation in header:** [stb_truetype.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2355) · [LMX adapter: text.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2308)

  Source: [stb_truetype.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2308) · [stb_truetype.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9a81821d53cfb931).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:863 (stb: stbtt_GetGlyphShape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2308)

- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2248)

  **Call shape [`stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L2248):**

  ```lm2
  text\font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
  ```

  **Implementation in header:** [stb_truetype.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2375) · [LMX adapter: text.lm2:2238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2238)

  Source: [stb_truetype.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2238) · [stb_truetype.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_461d6ab56b748f98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:816 (stb: stbtt_GetGlyphVMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2238)

- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2467)

  **Call shape [`stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L2467):**

  ```lm2
  text\font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
  ```

  **Implementation in header:** [stb_truetype.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2396) · [LMX adapter: text.lm2:2458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2458)

  Source: [stb_truetype.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2458) · [stb_truetype.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2458)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_005b33f77b8b2ad4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:829 (stb: stbtt_GetKerningTable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2458)

- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2885)

  **Call shape [`stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L2885):**

  ```lm2
  text\font\stb\stbtt_GetKerningTableLength(input_info)
  ```

  <a id="worked-capi_188da48024c3241a"></a>
  **LMX example · `stbtt_GetKerningTableLength`**

  Compare the result of `stbtt_GetKerningTableLength` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := text\font\stb\stbtt_GetKerningTableLength(info)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [stb_truetype.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2381) · [LMX adapter: text.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2880)

  Source: [stb_truetype.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-828) · [LMX adapter: text.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_188da48024c3241a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:828 (stb: stbtt_GetKerningTableLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-828) · [LMX adapter: text.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2880)

- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1774)

  **Call shape [`stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L1774):**

  ```lm2
  text\font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
  ```

  **Implementation in header:** [stb_truetype.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4467) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760)

  Source: [stb_truetype.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760) · [stb_truetype.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e8233bff2977512d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:568 (stb: stbtt_GetScaledFontVMetrics)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1760)

- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2044)

  **Call shape [`stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L2044):**

  ```lm2
  text\font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
  ```

  **Implementation in header:** [stb_truetype.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1692) · [LMX adapter: text.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2037)

  Source: [stb_truetype.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-859) · [LMX adapter: text.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_734526c0ee35157a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:859 (stb: stbtt_IsGlyphEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-859) · [LMX adapter: text.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2037)

- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2629)

  the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character

  **Call shape [`stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L2629):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
  ```

  **Implementation in header:** [stb_truetype.h:3917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3917) · [LMX adapter: text.lm2:2610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2610)

  Source: [stb_truetype.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-901) · [LMX adapter: text.lm2:2610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2610) · [stb_truetype.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-904) · [LMX adapter: text.lm2:2610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2610)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_63faa20bd83e533c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:904 (stb: stbtt_MakeCodepointBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-904) · [LMX adapter: text.lm2:2610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2610)

- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2579)

  the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes. Call stbtt_GetCodepointBitmapBox to get the width and height and positioning info for it first.

  **Call shape [`stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2579):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
  ```

  **Implementation in header:** [stb_truetype.h:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3907) · [LMX adapter: text.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2554)

  Source: [stb_truetype.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-905) · [LMX adapter: text.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2554) · [stb_truetype.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-910) · [LMX adapter: text.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_680ed38b98edbeed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:910 (stb: stbtt_MakeCodepointBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-910) · [LMX adapter: text.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2554)

- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2549)

  same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character

  **Call shape [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2549):**

  ```lm2
  text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
  ```

  **Implementation in header:** [stb_truetype.h:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3902) · [LMX adapter: text.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2518)

  Source: [stb_truetype.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-911) · [LMX adapter: text.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2518) · [stb_truetype.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-914) · [LMX adapter: text.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a0a81f19afa31936).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:914 (stb: stbtt_MakeCodepointBitmapSubpixelPrefilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-914) · [LMX adapter: text.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2518)

- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2651)

  **Call shape [`stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L2651):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
  ```

  **Implementation in header:** [stb_truetype.h:3892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3892) · [LMX adapter: text.lm2:2633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2633)

  Source: [stb_truetype.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2633) · [stb_truetype.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2633)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_031a6f26cb84b557).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:933 (stb: stbtt_MakeGlyphBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2633)

- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2605)

  **Call shape [`stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L2605):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
  ```

  **Implementation in header:** [stb_truetype.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3873) · [LMX adapter: text.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2583)

  Source: [stb_truetype.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2583) · [stb_truetype.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2583)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a52be9f9ed95f5f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:934 (stb: stbtt_MakeGlyphBitmapSubpixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2583)

- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2514)

  **Call shape [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L2514):**

  ```lm2
  text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
  ```

  **Implementation in header:** [stb_truetype.h:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4299) · [LMX adapter: text.lm2:2484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2484)

  Source: [stb_truetype.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2484) · [stb_truetype.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c082555542385f1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:935 (stb: stbtt_MakeGlyphBitmapSubpixelPrefilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2484)

- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2779)

  Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.

  **Call shape [`stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L2779):**

  ```lm2
  text\font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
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

  **Implementation in header:** [stb_truetype.h:4120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4120) · [LMX adapter: text.lm2:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2771)

  Source: [stb_truetype.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-640) · [LMX adapter: text.lm2:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2771) · [stb_truetype.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-655) · [LMX adapter: text.lm2:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ee76426260126798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:655 (stb: stbtt_PackSetSkipMissingCodepoints)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-655) · [LMX adapter: text.lm2:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2771)

<a id="purpose-rasterization"></a>
## Rasterization and bitmaps

Convert font size to scale, then rasterize individual glyphs or pack a set into an atlas. Packing returns placement coordinates; release allocated bitmaps and SDFs with matching functions.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Rasterization scale/shift, pixel size, padding and oversampling. These settings define the resulting bitmap/SDF geometry. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | A raster buffer with dimensions and row stride. In bitmap getters, width/height and xoff/yoff receive size and position relative to the glyph origin. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Atlas-packing context, character ranges and their count. Rects supplies/receives placement; chardata stores information for later glyph rendering. |

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1800)

  **Call shape [`stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L1800):**

  ```lm2
  text\font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
  ```

  **Implementation in header:** [stb_truetype.h:5179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5179) · [LMX adapter: text.lm2:1779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1779)

  Source: [stb_truetype.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1779) · [stb_truetype.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_31c1b15144c8f4fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:537 (stb: stbtt_BakeFontBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1779)

- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2869)

  fills svg with the character's SVG data. returns data size or 0 if SVG not found.

  **Call shape [`stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L2869):**

  ```lm2
  text\font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  BITMAP RENDERING

  </details>

  **Implementation in header:** [stb_truetype.h:3823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3823) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862)

  Source: [stb_truetype.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-880) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862) · [stb_truetype.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-888) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_54f6f7d976b3da29).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:888 (stb: stbtt_FreeBitmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-888) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862)

- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2875)

  **Call shape [`stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L2875):**

  ```lm2
  text\font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
  ```

  **Implementation in header:** [stb_truetype.h:4889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4889) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862)

  Source: [stb_truetype.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862) · [stb_truetype.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b83cb527a23b4f75).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:962 (stb: stbtt_FreeSDF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2862)

- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1824)

  **Call shape [`stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L1824):**

  ```lm2
  text\font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
  ```

  **Implementation in header:** [stb_truetype.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3974) · [LMX adapter: text.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1805)

  Source: [stb_truetype.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-553) · [LMX adapter: text.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1805) · [stb_truetype.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-554) · [LMX adapter: text.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1805)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_76c8c0417902bfe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:553 (stb: stbtt_GetBakedQuad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-553) · [LMX adapter: text.lm2:1805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1805)

- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2678)

  If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph. If skip=0, which is the default, then codepoints without a glyph received the font's "missing character" glyph, typically an empty box by convention.

  **Call shape [`stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L2678):**

  ```lm2
  text\font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
  ```

  **Implementation in header:** [stb_truetype.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4480) · [LMX adapter: text.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2656)

  Source: [stb_truetype.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-656) · [LMX adapter: text.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2656) · [stb_truetype.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-661) · [LMX adapter: text.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_08a4515e10f25499).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:661 (stb: stbtt_GetPackedQuad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-661) · [LMX adapter: text.lm2:2656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2656)

- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2841)

  **Call shape [`stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L2841):**

  ```lm2
  text\font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
  ```

  **Implementation in header:** [stb_truetype.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4072) · [LMX adapter: text.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2824)

  Source: [stb_truetype.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2824) · [stb_truetype.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe01a7618666fb74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:592 (stb: stbtt_PackBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2824)

- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2898)

  Initializes a packing context stored in the passed-in stbtt_pack_context. Future calls using this context will pack characters into the bitmap passed in here: a 1-channel bitmap that is width * height. stride_in_bytes is the distance from one row to the next (or 0 to mean they are packed tightly together). "padding" is the amount of padding to leave between each character (normally you want '1' for bitmaps you'll use as textures with bilinear filtering).

  **Call shape [`stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L2898):**

  ```lm2
  text\font\stb\stbtt_PackEnd(input_spc)
  ```

  <a id="worked-capi_f5a045ed7289a027"></a>
  **LMX example · `stbtt_PackEnd`**

  Count calls to `stbtt_PackEnd` while processing the next item.

  ```lm2
  if: hasItem
      text\font\stb\stbtt_PackEnd(spc)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0 on failure, 1 on success.

  </details>

  **Implementation in header:** [stb_truetype.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4104) · [LMX adapter: text.lm2:2890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2890)

  Source: [stb_truetype.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-593) · [LMX adapter: text.lm2:2890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2890) · [stb_truetype.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-603) · [LMX adapter: text.lm2:2890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f5a045ed7289a027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:603 (stb: stbtt_PackEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-603) · [LMX adapter: text.lm2:2890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2890)

- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2748)

  Cleans up the packing context and frees all memory.

  **Call shape [`stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L2748):**

  ```lm2
  text\font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
  ```

  **Implementation in header:** [stb_truetype.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4455) · [LMX adapter: text.lm2:2729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2729)

  Source: [stb_truetype.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-604) · [LMX adapter: text.lm2:2729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2729) · [stb_truetype.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-608) · [LMX adapter: text.lm2:2729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c040ced8deb7e132).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:608 (stb: stbtt_PackFontRange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-608) · [LMX adapter: text.lm2:2729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2729)

- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2766)

  **Call shape [`stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L2766):**

  ```lm2
  text\font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
  ```

  **Implementation in header:** [stb_truetype.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4419) · [LMX adapter: text.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2753)

  Source: [stb_truetype.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2753) · [stb_truetype.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_953f8a6f064acbd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:633 (stb: stbtt_PackFontRanges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2753)

- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2797)

  **Call shape [`stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L2797):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  **Implementation in header:** [stb_truetype.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4264) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

  Source: [stb_truetype.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784) · [stb_truetype.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f1aabfbcccd96c88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:667 (stb: stbtt_PackFontRangesGatherRects)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2819)

  **Call shape [`stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L2819):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
  ```

  **Implementation in header:** [stb_truetype.h:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4414) · [LMX adapter: text.lm2:2811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2811)

  Source: [stb_truetype.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2811) · [stb_truetype.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8280e185506b6a15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:668 (stb: stbtt_PackFontRangesPackRects)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2811)

- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2806)

  **Call shape [`stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L2806):**

  ```lm2
  text\font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
  ```

  **Implementation in header:** [stb_truetype.h:4323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4323) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

  Source: [stb_truetype.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784) · [stb_truetype.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e594ce634eeed8a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:669 (stb: stbtt_PackFontRangesRenderIntoRects)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2857)

  Creates character bitmaps from multiple ranges of characters stored in ranges. This will usually create a better-packed bitmap than multiple calls to stbtt_PackFontRange. Note that you can call this multiple times within a single PackBegin/PackEnd.

  **Call shape [`stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L2857):**

  ```lm2
  text\font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
  ```

  **Implementation in header:** [stb_truetype.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4110) · [LMX adapter: text.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2846)

  Source: [stb_truetype.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-634) · [LMX adapter: text.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2846) · [stb_truetype.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-639) · [LMX adapter: text.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cf3483946d7657a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:639 (stb: stbtt_PackSetOversampling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-639) · [LMX adapter: text.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2846)

- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2710)

  rasterize a shape with quadratic beziers into a bitmap

  **Call shape [`stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L2710):**

  ```lm2
  text\font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
  ```

  **Implementation in header:** [stb_truetype.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3810) · [LMX adapter: text.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2683)

  Source: [stb_truetype.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-947) · [LMX adapter: text.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2683) · [stb_truetype.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-948) · [LMX adapter: text.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fb7dd1bb3b3e8b53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:948 (stb: stbtt_Rasterize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-948) · [LMX adapter: text.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2683)

<a id="purpose-font"></a>
## Fonts and options

A file can contain several fonts. Select an offset and initialize before reading names, global metrics and bounds; retain the original bytes while using the font.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Font-name record identifiers or two strings/lengths to compare. Output_buffer with its capacity receives the font’s default full name in UTF-8. |

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1721)

  **Call shape [`stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L1721):**

  ```lm2
  text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
  ```

  **Implementation in header:** [stb_truetype.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5206) · [LMX adapter: text.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1710)

  Source: [stb_truetype.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1710) · [stb_truetype.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ba1ec8be22fdecc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1049 (stb: stbtt_CompareUTF8toUTF16_bigendian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1710)

- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1739)

  These functions compute a discretized SDF field for a single character, suitable for storing in a single-channel texture, sampling with bilinear filtering, and testing against larger than some threshold to produce scalable fonts. info -- the font scale -- controls the size of the resulting SDF bitmap, same as it would be creating a regular bitmap glyph/codepoint -- the character to generate the SDF for padding -- extra "pixels" around the character which are filled with the distance to the character (not 0), which allows effects like bit outlines onedge_value -- value 0-255 to test the SDF against to reconstruct the character (i.e. the isocontour of the character) pixel_dist_scale -- what value the SDF should increase by when moving one SDF "pixel" away from the edge (on the 0..255 scale) if positive, > onedge_value is inside; if negative, < onedge_value is inside width,height -- output height & width of the SDF bitmap (including padding) xoff,yoff -- output origin of the character return value -- a 2D array of bytes 0..255, width*height in size

  **Call shape [`stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L1739):**

  ```lm2
  text\font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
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

  **Implementation in header:** [stb_truetype.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5201) · [LMX adapter: text.lm2:1726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1726)

  Source: [stb_truetype.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-967) · [LMX adapter: text.lm2:1726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1726) · [stb_truetype.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1038) · [LMX adapter: text.lm2:1726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1726)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1d388d4ec20cd9ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1038 (stb: stbtt_FindMatchingFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1038) · [LMX adapter: text.lm2:1726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1726)

- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2033)

  frees the data allocated above

  **Call shape [`stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L2033):**

  ```lm2
  text\font\stb\stbtt_FindSVGDoc(input_info input_gl)
  ```

  **Implementation in header:** [stb_truetype.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2790) · [LMX adapter: text.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2025)

  Source: [stb_truetype.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-875) · [LMX adapter: text.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2025) · [stb_truetype.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-877) · [LMX adapter: text.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_34837e5b78113425).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:877 (stb: stbtt_FindSVGDoc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-877) · [LMX adapter: text.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2025)

- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2479)

  returns # of vertices and fills *vertices with the pointer to them these are expressed in "unscaled" coordinates

  **Call shape [`stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L2479):**

  ```lm2
  text\font\stb\stbtt_FreeShape(input_info input_vertices)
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

  **Implementation in header:** [stb_truetype.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2785) · [LMX adapter: text.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2472)

  Source: [stb_truetype.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-864) · [LMX adapter: text.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2472) · [stb_truetype.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-874) · [LMX adapter: text.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a1664a7c19edeba7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:874 (stb: stbtt_FreeShape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-874) · [LMX adapter: text.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2472)

- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2453)

  analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).

  **Call shape [`stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L2453):**

  ```lm2
  text\font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 1 on success (table present), 0 on failure.

  </details>

  **Implementation in header:** [stb_truetype.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2749) · [LMX adapter: text.lm2:2439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2439)

  Source: [stb_truetype.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-791) · [LMX adapter: text.lm2:2439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2439) · [stb_truetype.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-796) · [LMX adapter: text.lm2:2439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2439)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0f3421ec8b0096aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:796 (stb: stbtt_GetFontBoundingBox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-796) · [LMX adapter: text.lm2:2439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2439)

- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2347)

  returns the string (which may be big-endian double byte, e.g. for unicode) and puts the length in bytes in *length.

  **Call shape [`stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L2347):**

  ```lm2
  text\font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  some of the values for the IDs are below; for more see the truetype spec:
  https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
  http://www.microsoft.com/typography/otspec/name.htm

  </details>

  **Implementation in header:** [stb_truetype.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5041) · [LMX adapter: text.lm2:2336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2336)

  Source: [stb_truetype.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1054) · [LMX adapter: text.lm2:2336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2336) · [stb_truetype.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1061) · [LMX adapter: text.lm2:2336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b7d3d3b0e0ccc2fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1061 (stb: stbtt_GetFontNameDefault)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1061) · [LMX adapter: text.lm2:2336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2336)

- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2369)

  returns 1/0 whether the first string interpreted as utf8 is identical to the second string interpreted as big-endian utf16... useful for strings from next func

  **Call shape [`stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L2369):**

  ```lm2
  text\font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
  ```

  **Implementation in header:** [stb_truetype.h:4946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4946) · [LMX adapter: text.lm2:2352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2352)

  Source: [stb_truetype.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1050) · [LMX adapter: text.lm2:2352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2352) · [stb_truetype.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1053) · [LMX adapter: text.lm2:2352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a7978dd191a94fd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1053 (stb: stbtt_GetFontNameString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1053) · [LMX adapter: text.lm2:2352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2352)

- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1755)

  This function will determine the number of fonts in a font file. TrueType collection (.ttc) files may contain multiple fonts, while TrueType font (.ttf) files only contain one font. The number of fonts can be used for indexing with the previous function where the index is between zero and one less than the total fonts. If an error occurs, -1 is returned.

  **Call shape [`stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L1755):**

  ```lm2
  text\font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
  ```

  **Implementation in header:** [stb_truetype.h:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5186) · [LMX adapter: text.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1744)

  Source: [stb_truetype.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-702) · [LMX adapter: text.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1744) · [stb_truetype.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-708) · [LMX adapter: text.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a63cb12e8e481b00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:708 (stb: stbtt_GetFontOffsetForIndex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-708) · [LMX adapter: text.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1744)

- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1705)

  ///////////////////////////////////////////////////////////////////////////

  **Call shape [`stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L1705):**

  ```lm2
  text\font\stb\stbtt_GetNumberOfFonts(input_data)
  ```

  <a id="worked-capi_2b0769f198608214"></a>
  **LMX example · `stbtt_GetNumberOfFonts`**

  Compare the result of `stbtt_GetNumberOfFonts` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := text\font\stb\stbtt_GetNumberOfFonts(data)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  FONT LOADING

  </details>

  **Implementation in header:** [stb_truetype.h:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5191) · [LMX adapter: text.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1699)

  Source: [stb_truetype.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-695) · [LMX adapter: text.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1699) · [stb_truetype.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-701) · [LMX adapter: text.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2b0769f198608214).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:701 (stb: stbtt_GetNumberOfFonts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-701) · [LMX adapter: text.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1699)

- [`text\font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2724)

  **Call shape [`stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L2724):**

  ```lm2
  text\font\stb\stbtt_InitFont(input_info input_data input_offset)
  ```

  **Implementation in header:** [stb_truetype.h:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5196) · [LMX adapter: text.lm2:2715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2715)

  Source: [stb_truetype.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2715) · [stb_truetype.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2715)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_064eb1312e950004).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:737 (stb: stbtt_InitFont)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2715)

- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1838)

  computes a scale factor to produce a font whose width is 'pixels' wide. Width is measured as the distance from the left-side-bearing to the right-side-bearing

  **Call shape [`stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L1838):**

  ```lm2
  text\font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
  ```

  **Implementation in header:** [stb_truetype.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2779) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

  Source: [stb_truetype.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-771) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829) · [stb_truetype.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-774) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_24bd89dac92d4325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:774 (stb: stbtt_ScaleForMappingEmToPixels)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-774) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1847)

  If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions. Returns 0 if the character codepoint is not defined in the font.

  **Call shape [`stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L1847):**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ///////////////////////////////////////////////////////////////////////////

  CHARACTER PROPERTIES

  </details>

  **Implementation in header:** [stb_truetype.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2767) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

  Source: [stb_truetype.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-750) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829) · [stb_truetype.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-762) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_949ec7b55761d7bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:762 (stb: stbtt_ScaleForPixelHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-762) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1857)

  computes a scale factor to produce a font whose "height" is 'pixels' tall. Height is measured as the distance from the highest ascender to the lowest descender; in other words, it's equivalent to calling stbtt_GetFontVMetrics and computing: scale = pixels / (ascent - descent) so if you prefer to measure height by the ascent only, use a similar calculation.

  **Call shape [`stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L1857):**

  ```lm2
  text\font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
  ```

  **Implementation in header:** [stb_truetype.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2773) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

  Source: [stb_truetype.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-763) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829) · [stb_truetype.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-770) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_424663d9156b1df2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:770 (stb: stbtt_ScaleForPixelWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-770) · [LMX adapter: text.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1829)

[All operator groups](../operators.en.md)
