# Reading creature artwork

This is the offline asset bank for the small decorative creatures in the
Lingvamyxa (LMX) reading illustrations. Each diagram uses two to seven creatures,
approximately 30 native SVG units high. Their positions must leave the diagram's
labels, arrows and data unobstructed.

## Contents and provenance

The bank has 18 choices, six from each of three Kenney collections:

| Collection | Included choices | Preparation |
| --- | --- | --- |
| Animal Pack Redux | Frog, owl, panda, rabbit, sloth and penguin | Original round outlined PNGs, reduced in size |
| Jumper Pack | Tan and lavender bunnies, each standing, walking and jumping | Original complete player PNGs, reduced in size |
| Monster Builder Pack | Blue, green, coral, yellow, white and cocoa creatures | Original body, limb, eye, smile and ear or antenna parts assembled into friendly poses |

The files in `sources/` are exact, unmodified PNG members of the original
downloaded archives. Monster poses contain only the pack's original parts;
their placements and scale factors are recorded in the manifest. No generated
replacement art, sheet backgrounds, logos, credit banners, weapons or angry
expressions are included.

`collection-links.json` records each collection's author, source page, direct
archive URL, archive SHA-256, CC0 license URL, and bundled original license
filename and SHA-256. `licenses/` contains the three original archive license
files without text normalization, plus the full CC0 1.0 text. `manifest.json`
records the exact archive member and SHA-256 for every source PNG, the recipe
for every creature, and the dimensions, byte count and SHA-256 of each rendered
sprite. Full archives are unnecessary for an offline rebuild because every
selected source file is bundled here.

The local `.gitattributes` preserves the upstream license line endings and
whitespace so their recorded hashes survive checkouts on different platforms.

All three collections are by Kenney (Kenney Vleugels), under CC0 1.0 Universal.
The source and rights links shown to readers belong together at the end of the
Russian and English reading indexes; individual pictures have no credit banner
or source footer. The technical diagrams surrounding these sprites retain
their own separately stated license.

## Rendering and deterministic selection

`../../tools/reading_art_assets.py` supplies:

```python
get_creatures(seed: str, count: int) -> list[dict]
get_collections() -> tuple[dict, ...]
```

Each creature record has `id`, `collection`, `data_uri`, `width` and `height`.
Use the language-independent figure variant as the seed and preserve the
returned aspect ratio. The shipped PNGs are 60 pixels high, ready to display at
about 30 units high, with transparent backgrounds and a small 64-color palette.
Embedding their data URIs keeps generated SVGs self-contained. A normal
documentation build requires only the Python standard library and reads only
local bytes.

The selector interleaves a SHA-256 seeded order of the three collections. A
two-creature picture always uses two different collections; every larger
picture uses all three. Collection counts within a picture differ by at most
one, and no creature repeats within that picture. A separate seeded order
selects each pack's creatures. Selection has no global random state and does
not depend on filesystem order, Python's hash seed, the current language, or
the order in which figures are rendered. The same seed and count therefore
select the same sequence on later builds.

## Offline verification and rebuilding

From the repository root:

```sh
python -B docs/core_catalog/tools/reading_art_assets.py --verify
python -B docs/core_catalog/tools/reading_art_assets.py --rebuild
```

Verification checks the local source, sprite and license hashes and sprite
dimensions. Rebuilding requires Pillow; its version and the resize and palette
settings are recorded in `manifest.json`. Rebuilding with those settings and
the recorded Pillow version produces the same sprite bytes. The operation
uses the bundled originals, applies the recorded part placements, crops unused
transparent margins, resizes with Lanczos sampling, and encodes a small PNG
palette. It never downloads assets. Palette reduction and resizing are the
only visual changes to the complete animal and bunny artwork.

When changing a choice, preserve the exact original bytes and archive member
name, update its provenance and recipe, rebuild, and inspect the result at the
30-unit display size on the reading canvas. Keep collection sizes balanced and
retain the count and collection-mixing guarantees above.
