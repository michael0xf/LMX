# Fonts

Fonts — the stb library.

[All operator groups](../operators.en.md)

Group: `text\font`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |

## Contents

- [Glyphs and metrics](#purpose-glyphs)
- [Rasterization and bitmaps](#purpose-rasterization)
- [Fonts and options](#purpose-font)

<a id="purpose-glyphs"></a>
## Glyphs and metrics

A code point maps to a glyph index in the selected font. Metrics define placement and advance, outlines define geometry, and bitmaps or SDFs provide raster representations.

- `text\font\stbtt_FindGlyphIndex` — If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions.
- `text\font\stbtt_GetCodepointBitmap` — allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.
- `text\font\stbtt_GetCodepointBitmapBox` — get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)
- `text\font\stbtt_GetCodepointBitmapBoxSubpixel` — same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character
- `text\font\stbtt_GetCodepointBitmapSubpixel` — the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character
- `text\font\stbtt_GetCodepointBox` — Gets the bounding box of the visible part of the glyph, in unscaled coordinates
- `text\font\stbtt_GetCodepointHMetrics` — leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates
- `text\font\stbtt_GetCodepointKernAdvance` — an additional amount to add to the 'advance' value between ch1 and ch2
- `text\font\stbtt_GetCodepointSDF`
- `text\font\stbtt_GetCodepointSVG`
- `text\font\stbtt_GetCodepointShape`
- `text\font\stbtt_GetFontHMetrics`
- `text\font\stbtt_GetFontUnderlineMetrics` — the underline position and thickness as defined in the "post" table
- `text\font\stbtt_GetFontVMetrics`
- `text\font\stbtt_GetFontVMetricsOS2` — analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).
- `text\font\stbtt_GetGlyphBitmap`
- `text\font\stbtt_GetGlyphBitmapBox`
- `text\font\stbtt_GetGlyphBitmapBoxSubpixel`
- `text\font\stbtt_GetGlyphBitmapSubpixel`
- `text\font\stbtt_GetGlyphBox`
- `text\font\stbtt_GetGlyphHMetrics`
- `text\font\stbtt_GetGlyphKernAdvance`
- `text\font\stbtt_GetGlyphSDF`
- `text\font\stbtt_GetGlyphSVG` — fills svg with the character's SVG data. returns data size or 0 if SVG not found.
- `text\font\stbtt_GetGlyphShape`
- `text\font\stbtt_GetGlyphVMetrics`
- `text\font\stbtt_GetKerningTable` — Retrieves a complete list of all of the kerning pairs provided by the font stbtt_GetKerningTable never writes more than table_length entries and returns how many entries it did write.
- `text\font\stbtt_GetKerningTableLength`
- `text\font\stbtt_GetScaledFontVMetrics` — Query the font vertical metrics without having to create a font first.
- `text\font\stbtt_IsGlyphEmpty`
- `text\font\stbtt_MakeCodepointBitmap` — the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes.
- `text\font\stbtt_MakeCodepointBitmapSubpixel` — same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character
- `text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter` — same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)
- `text\font\stbtt_MakeGlyphBitmap`
- `text\font\stbtt_MakeGlyphBitmapSubpixel`
- `text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`
- `text\font\stbtt_PackSetSkipMissingCodepoints` — If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph.

<a id="purpose-rasterization"></a>
## Rasterization and bitmaps

Convert font size to scale, then rasterize individual glyphs or pack a set into an atlas. Packing returns placement coordinates; release allocated bitmaps and SDFs with matching functions.

- `text\font\stbtt_BakeFontBitmap`
- `text\font\stbtt_FreeBitmap`
- `text\font\stbtt_FreeSDF`
- `text\font\stbtt_GetBakedQuad`
- `text\font\stbtt_GetPackedQuad`
- `text\font\stbtt_PackBegin` — Initializes a packing context stored in the passed-in stbtt_pack_context.
- `text\font\stbtt_PackEnd` — Cleans up the packing context and frees all memory.
- `text\font\stbtt_PackFontRange` — Create character bitmaps from the font at `font_index` in `fontdata`; `font_index=0` selects the first font.
- `text\font\stbtt_PackFontRanges` — Creates character bitmaps from multiple ranges of characters stored in ranges.
- `text\font\stbtt_PackFontRangesGatherRects`
- `text\font\stbtt_PackFontRangesPackRects`
- `text\font\stbtt_PackFontRangesRenderIntoRects` — Render font ranges into rectangles placed by the `GatherRects` and `PackRects` stages; together these stages perform the packing corresponding to `stbtt_PackFontRanges()`.
- `text\font\stbtt_PackSetOversampling` — Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.
- `text\font\stbtt_Rasterize`

<a id="purpose-font"></a>
## Fonts and options

A file can contain several fonts. Select an offset and initialize before reading names, global metrics and bounds; retain the original bytes while using the font.

- `text\font\stbtt_CompareUTF8toUTF16_bigendian`
- `text\font\stbtt_FindMatchingFont`
- `text\font\stbtt_FindSVGDoc`
- `text\font\stbtt_FreeShape`
- `text\font\stbtt_GetFontBoundingBox` — the bounding box around all possible characters
- `text\font\stbtt_GetFontNameDefault`
- `text\font\stbtt_GetFontNameString`
- `text\font\stbtt_GetFontOffsetForIndex` — Get the font offset by index in a `.ttf`/`.ttc` file. Indices start at 0; an out-of-range index returns -1.
- `text\font\stbtt_GetNumberOfFonts` — This function will determine the number of fonts in a font file.
- `text\font\stbtt_InitFont` — Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system.
- `text\font\stbtt_ScaleForMappingEmToPixels` — computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall.
- `text\font\stbtt_ScaleForPixelHeight` — computes a scale factor to produce a font whose "height" is 'pixels' tall.
- `text\font\stbtt_ScaleForPixelWidth` — computes a scale factor to produce a font whose width is 'pixels' wide.

[All operator groups](../operators.en.md)
