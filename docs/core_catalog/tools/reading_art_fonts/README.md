# Reading illustration fonts

The approved reading illustrations use smooth, heavy, rounded letters and the
same typeface for Russian and English. `Nunito-Black.ttf` is a static instance
of Nunito at its maximum supported weight, **1000**. Its outlines are the
font's actual weight-1000 outlines; no synthetic bolding, image-generated
letters, or substitution of Cyrillic with Latin lookalikes is used.

Nunito is distributed under the **SIL Open Font License 1.1**, reproduced in
`Nunito-OFL.txt`. `DejaVuSans-Symbols.ttf` is a subset of DejaVu Sans for
combining marks, Greek and mathematical symbols, including the right arrow
and dotted combining circle. Its separate license is reproduced in
`DejaVuSans-LICENSE.txt`. It does not replace Cyrillic letters.

`manifest.json` records source and generated SHA-256 hashes, the weight
instance, retained fallback ranges, and the corresponding licenses. Both
fonts are bundled for offline, reproducible rebuilding. FontTools is the
build dependency used to measure outlines and make per-image subsets.

Each generated SVG embeds only its required glyphs as a WOFF font. WOFF's
zlib compression avoids a platform-specific Brotli dependency. Font family
names are unique to the glyph subset, so several inline illustrations can
coexist safely. The SVG also includes the complete license text in its
provenance metadata and retains visible, accessible text nodes.

Body labels are **28 physical CSS pixels**, and titles are **36 physical CSS
pixels**. Large letters in the typography and Unicode teaching diagrams are
intentional specimens. Layout may wrap words, enlarge cards, continue a
pipeline vertically, or grow the canvas; it never shrinks the letters or
sets a smaller intrinsic SVG size than the viewBox.
