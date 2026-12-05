# Fonts

Fonts — the stb library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\font`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1995) | Image loading and processing, fonts, geometry and utility containers. |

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

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/bindings/text.lm2#L3622) — If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions.
- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L3629) — allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.
- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L3630) — get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)
- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L3631) — same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character
- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L3632) — the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character
- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/bindings/text.lm2#L3633) — Gets the bounding box of the visible part of the glyph, in unscaled coordinates
- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/bindings/text.lm2#L3634) — leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates
- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L3635) — an additional amount to add to the 'advance' value between ch1 and ch2
- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/bindings/text.lm2#L3636)
- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/bindings/text.lm2#L3637)
- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/bindings/text.lm2#L3638)
- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/bindings/text.lm2#L3640)
- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/bindings/text.lm2#L3644) — the underline position and thickness as defined in the "post" table
- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L3645)
- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/bindings/text.lm2#L3646) — analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).
- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L3647)
- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/bindings/text.lm2#L3648)
- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/bindings/text.lm2#L3649)
- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L3650)
- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/bindings/text.lm2#L3651)
- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/bindings/text.lm2#L3652)
- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/bindings/text.lm2#L3653)
- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/bindings/text.lm2#L3654)
- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/bindings/text.lm2#L3655) — fills svg with the character's SVG data. returns data size or 0 if SVG not found.
- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/bindings/text.lm2#L3656)
- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/bindings/text.lm2#L3657)
- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/bindings/text.lm2#L3658) — Retrieves a complete list of all of the kerning pairs provided by the font stbtt_GetKerningTable never writes more than table_length entries and returns how many entries it did write.
- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/bindings/text.lm2#L3659)
- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/bindings/text.lm2#L3662) — Query the font vertical metrics without having to create a font first.
- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/bindings/text.lm2#L3664)
- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/bindings/text.lm2#L3665) — the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes.
- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L3666) — same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character
- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L3667) — same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)
- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/bindings/text.lm2#L3668)
- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/bindings/text.lm2#L3669)
- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/bindings/text.lm2#L3670)
- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/bindings/text.lm2#L3679) — If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph.

<a id="purpose-rasterization"></a>
## Rasterization and bitmaps

Convert font size to scale, then rasterize individual glyphs or pack a set into an atlas. Packing returns placement coordinates; release allocated bitmaps and SDFs with matching functions.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `fontdata`, `font_index`, `data`, `offset` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `scale_x`, `scale_y`, `shift_x`, `shift_y`, `pixel_height`, `font_size`, `padding`, `h_oversample` | Rasterization scale/shift, pixel size, padding and oversampling. These settings define the resulting bitmap/SDF geometry. |
| `pixels`, `bitmap`, `width`, `height`, `stride_in_bytes` | A raster buffer with dimensions and row stride. In bitmap getters, width/height and xoff/yoff receive size and position relative to the glyph origin. |
| `spc`, `ranges`, `num_ranges`, `rects`, `chardata`, `num_rects`, `first_char`, `num_chars` | Atlas-packing context, character ranges and their count. Rects supplies/receives placement; chardata stores information for later glyph rendering. |

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/bindings/text.lm2#L3620)
- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/bindings/text.lm2#L3625)
- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/bindings/text.lm2#L3626)
- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/bindings/text.lm2#L3628)
- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/bindings/text.lm2#L3661)
- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/bindings/text.lm2#L3671) — Initializes a packing context stored in the passed-in stbtt_pack_context.
- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/bindings/text.lm2#L3672) — Cleans up the packing context and frees all memory.
- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/bindings/text.lm2#L3673) — Create character bitmaps from the font at `font_index` in `fontdata`; `font_index=0` selects the first font.
- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/bindings/text.lm2#L3674) — Creates character bitmaps from multiple ranges of characters stored in ranges.
- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/bindings/text.lm2#L3675)
- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/bindings/text.lm2#L3676)
- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/bindings/text.lm2#L3677) — Render font ranges into rectangles placed by the `GatherRects` and `PackRects` stages; together these stages perform the packing corresponding to `stbtt_PackFontRanges()`.
- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/bindings/text.lm2#L3678) — Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.
- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/bindings/text.lm2#L3680)

<a id="purpose-font"></a>
## Fonts and options

A file can contain several fonts. Select an offset and initialize before reading names, global metrics and bounds; retain the original bytes while using the font.

| Arguments | Meaning and use |
| --- | --- |
| `info`, `data`, `font`, `fontdata`, `offset`, `index` | A font, its source bytes/offset and a Unicode code point or glyph index. Retain font bytes while the font object is used. |
| `platformID`, `encodingID`, `languageID`, `nameID`, `name`, `s1`, `len1`, `s2` | Font-name record identifiers or two strings/lengths to compare. Output_buffer with its capacity receives the font’s default full name in UTF-8. |

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/bindings/text.lm2#L3621)
- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/bindings/text.lm2#L3623)
- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/bindings/text.lm2#L3624)
- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/bindings/text.lm2#L3627)
- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/bindings/text.lm2#L3639) — the bounding box around all possible characters
- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/bindings/text.lm2#L3641)
- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/bindings/text.lm2#L3642)
- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/bindings/text.lm2#L3643) — Get the font offset by index in a `.ttf`/`.ttc` file. Indices start at 0; an out-of-range index returns -1.
- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/bindings/text.lm2#L3660) — This function will determine the number of fonts in a font file.
- [`text\font\stbtt_InitFont`](../../docs/core_catalog/bindings/text.lm2#L3663) — Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system.
- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/bindings/text.lm2#L3681) — computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall.
- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/bindings/text.lm2#L3682) — computes a scale factor to produce a font whose "height" is 'pixels' tall.
- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/bindings/text.lm2#L3683) — computes a scale factor to produce a font whose width is 'pixels' wide.

[All operator groups](../operators.en.md)
