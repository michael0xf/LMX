# Fonts

Fonts — the stb library.

[All operator groups](../operators.en.md)

Group: `text\font`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |

## Contents

- [Glyphs and metrics](#purpose-glyphs)
- [Rasterization and bitmaps](#purpose-rasterization)
- [Fonts and options](#purpose-font)

<a id="purpose-glyphs"></a>
## Glyphs and metrics

- [`text\font\stbtt_FindGlyphIndex`](../../docs/core_catalog/catalog/base_stb.lmx#L1626) — If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions.
- [`text\font\stbtt_GetCodepointBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1635) — allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.
- [`text\font\stbtt_GetCodepointBitmapBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1636) — get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)
- [`text\font\stbtt_GetCodepointBitmapBoxSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1637) — same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character
- [`text\font\stbtt_GetCodepointBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1638) — the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character
- [`text\font\stbtt_GetCodepointBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1639) — Gets the bounding box of the visible part of the glyph, in unscaled coordinates
- [`text\font\stbtt_GetCodepointHMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1640) — leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates
- [`text\font\stbtt_GetCodepointKernAdvance`](../../docs/core_catalog/catalog/base_stb.lmx#L1641) — an additional amount to add to the 'advance' value between ch1 and ch2
- [`text\font\stbtt_GetCodepointSDF`](../../docs/core_catalog/catalog/base_stb.lmx#L1642)
- [`text\font\stbtt_GetCodepointSVG`](../../docs/core_catalog/catalog/base_stb.lmx#L1643)
- [`text\font\stbtt_GetCodepointShape`](../../docs/core_catalog/catalog/base_stb.lmx#L1644)
- [`text\font\stbtt_GetFontHMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1647)
- [`text\font\stbtt_GetFontUnderlineMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1652) — the underline position and thickness as defined in the "post" table
- [`text\font\stbtt_GetFontVMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1653)
- [`text\font\stbtt_GetFontVMetricsOS2`](../../docs/core_catalog/catalog/base_stb.lmx#L1654) — analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).
- [`text\font\stbtt_GetGlyphBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1655)
- [`text\font\stbtt_GetGlyphBitmapBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1656)
- [`text\font\stbtt_GetGlyphBitmapBoxSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1657)
- [`text\font\stbtt_GetGlyphBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1658)
- [`text\font\stbtt_GetGlyphBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1659)
- [`text\font\stbtt_GetGlyphHMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1660)
- [`text\font\stbtt_GetGlyphKernAdvance`](../../docs/core_catalog/catalog/base_stb.lmx#L1661)
- [`text\font\stbtt_GetGlyphSDF`](../../docs/core_catalog/catalog/base_stb.lmx#L1662)
- [`text\font\stbtt_GetGlyphSVG`](../../docs/core_catalog/catalog/base_stb.lmx#L1663) — fills svg with the character's SVG data. returns data size or 0 if SVG not found.
- [`text\font\stbtt_GetGlyphShape`](../../docs/core_catalog/catalog/base_stb.lmx#L1664)
- [`text\font\stbtt_GetGlyphVMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1665)
- [`text\font\stbtt_GetKerningTable`](../../docs/core_catalog/catalog/base_stb.lmx#L1666) — Retrieves a complete list of all of the kerning pairs provided by the font stbtt_GetKerningTable never writes more than table_length entries and returns how many entries it did write.
- [`text\font\stbtt_GetKerningTableLength`](../../docs/core_catalog/catalog/base_stb.lmx#L1667)
- [`text\font\stbtt_GetScaledFontVMetrics`](../../docs/core_catalog/catalog/base_stb.lmx#L1671) — Query the font vertical metrics without having to create a font first.
- [`text\font\stbtt_IsGlyphEmpty`](../../docs/core_catalog/catalog/base_stb.lmx#L1674)
- [`text\font\stbtt_MakeCodepointBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1675) — the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes.
- [`text\font\stbtt_MakeCodepointBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1676) — same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character
- [`text\font\stbtt_MakeCodepointBitmapSubpixelPrefilter`](../../docs/core_catalog/catalog/base_stb.lmx#L1677) — same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)
- [`text\font\stbtt_MakeGlyphBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1678)
- [`text\font\stbtt_MakeGlyphBitmapSubpixel`](../../docs/core_catalog/catalog/base_stb.lmx#L1679)
- [`text\font\stbtt_MakeGlyphBitmapSubpixelPrefilter`](../../docs/core_catalog/catalog/base_stb.lmx#L1680)
- [`text\font\stbtt_PackSetSkipMissingCodepoints`](../../docs/core_catalog/catalog/base_stb.lmx#L1689) — If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph.

<a id="purpose-rasterization"></a>
## Rasterization and bitmaps

- [`text\font\stbtt_BakeFontBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1622)
- [`text\font\stbtt_FreeBitmap`](../../docs/core_catalog/catalog/base_stb.lmx#L1631)
- [`text\font\stbtt_FreeSDF`](../../docs/core_catalog/catalog/base_stb.lmx#L1632)
- [`text\font\stbtt_GetBakedQuad`](../../docs/core_catalog/catalog/base_stb.lmx#L1634)
- [`text\font\stbtt_GetPackedQuad`](../../docs/core_catalog/catalog/base_stb.lmx#L1670)
- [`text\font\stbtt_PackBegin`](../../docs/core_catalog/catalog/base_stb.lmx#L1681) — Initializes a packing context stored in the passed-in stbtt_pack_context.
- [`text\font\stbtt_PackEnd`](../../docs/core_catalog/catalog/base_stb.lmx#L1682) — Cleans up the packing context and frees all memory.
- [`text\font\stbtt_PackFontRange`](../../docs/core_catalog/catalog/base_stb.lmx#L1683) — Create character bitmaps from the font at `font_index` in `fontdata`; `font_index=0` selects the first font.
- [`text\font\stbtt_PackFontRanges`](../../docs/core_catalog/catalog/base_stb.lmx#L1684) — Creates character bitmaps from multiple ranges of characters stored in ranges.
- [`text\font\stbtt_PackFontRangesGatherRects`](../../docs/core_catalog/catalog/base_stb.lmx#L1685)
- [`text\font\stbtt_PackFontRangesPackRects`](../../docs/core_catalog/catalog/base_stb.lmx#L1686)
- [`text\font\stbtt_PackFontRangesRenderIntoRects`](../../docs/core_catalog/catalog/base_stb.lmx#L1687) — Render font ranges into rectangles placed by the `GatherRects` and `PackRects` stages; together these stages perform the packing corresponding to `stbtt_PackFontRanges()`.
- [`text\font\stbtt_PackSetOversampling`](../../docs/core_catalog/catalog/base_stb.lmx#L1688) — Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.
- [`text\font\stbtt_Rasterize`](../../docs/core_catalog/catalog/base_stb.lmx#L1690)

<a id="purpose-font"></a>
## Fonts and options

- [`text\font\stbtt_CompareUTF8toUTF16_bigendian`](../../docs/core_catalog/catalog/base_stb.lmx#L1624)
- [`text\font\stbtt_FindMatchingFont`](../../docs/core_catalog/catalog/base_stb.lmx#L1627)
- [`text\font\stbtt_FindSVGDoc`](../../docs/core_catalog/catalog/base_stb.lmx#L1629)
- [`text\font\stbtt_FreeShape`](../../docs/core_catalog/catalog/base_stb.lmx#L1633)
- [`text\font\stbtt_GetFontBoundingBox`](../../docs/core_catalog/catalog/base_stb.lmx#L1646) — the bounding box around all possible characters
- [`text\font\stbtt_GetFontNameDefault`](../../docs/core_catalog/catalog/base_stb.lmx#L1648)
- [`text\font\stbtt_GetFontNameString`](../../docs/core_catalog/catalog/base_stb.lmx#L1649)
- [`text\font\stbtt_GetFontOffsetForIndex`](../../docs/core_catalog/catalog/base_stb.lmx#L1650) — Get the font offset by index in a `.ttf`/`.ttc` file. Indices start at 0; an out-of-range index returns -1.
- [`text\font\stbtt_GetNumberOfFonts`](../../docs/core_catalog/catalog/base_stb.lmx#L1668) — This function will determine the number of fonts in a font file.
- [`text\font\stbtt_InitFont`](../../docs/core_catalog/catalog/base_stb.lmx#L1672) — Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system.
- [`text\font\stbtt_ScaleForMappingEmToPixels`](../../docs/core_catalog/catalog/base_stb.lmx#L1691) — computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall.
- [`text\font\stbtt_ScaleForPixelHeight`](../../docs/core_catalog/catalog/base_stb.lmx#L1692) — computes a scale factor to produce a font whose "height" is 'pixels' tall.
- [`text\font\stbtt_ScaleForPixelWidth`](../../docs/core_catalog/catalog/base_stb.lmx#L1693) — computes a scale factor to produce a font whose width is 'pixels' wide.

[All operator groups](../operators.en.md)
