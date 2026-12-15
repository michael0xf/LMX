# Small worlds and friendly visitors

The reading diagrams use a local, reproducible bank of **262 small pictures**
from the four Kenney collections requested by the author. Complete animals,
rabbits, hurt poses and hostile spiked characters are excluded.

| Collection | Pictures in the bank | Treatment |
| --- | ---: | --- |
| Monster Builder Pack | 146 | Two recognisable blue/green greeters from the original sample, plus 144 friendly combinations of original body, limb, eye and mouth parts |
| Planets | 66 | All 10 finished original planets, plus 56 worlds assembled from the original shaded spheres and surface layers |
| Jumper Pack | 14 | Non-animal flying visitors, winged visitors, a cloud and two suns; original PNGs resized |
| Splat Pack | 36 | Every original outline, tinted in soft colours and given a friendly face using Monster Builder parts |

The blue two-eyed greeter and green one-eyed greeter reproduce the designs in
Kenney's original `Sample.png`, also used as the reference for the approved LMX
mockup. Their bodies and facial features are assembled from the original parts;
they are not cut out of an AI-generated picture. Placement and proportions are
recorded in the recipes. Dark closed eyes and smiles are tinted pale gold on
the dark brown bodies so they remain visible at the small displayed size.

## Size and use

The derived sprites are 60 pixels high and normally appear about 30 SVG units
high. Their transparent margins are cropped. Each image keeps its aspect
ratio, a deterministic 64-colour palette and its original character silhouette.
The entire derived sprite set is about 362 KiB. Original PNGs and reproducible
recipes are kept in this source directory; they are not needed in the published
site. The SVGs embed only the selected tiny sprites.

`reading_art_assets.get_creatures(seed, count)` keeps the existing API. It returns
2–7 distinct images, each with `id`, `collection`, `kind`, `data_uri`, `width`
and `height`. Every selection includes at least two collections and at least
two alien, visitor or slime characters. Planets and clouds do not count toward
that minimum. The two language editions use the same
seed and therefore the same pictures.

Selection uses a fixed deck interleaved in proportion to the available unique
artwork. It does not force a small collection onto every page. Consecutive
numbered diagrams take separate nine-position blocks, avoiding repetition
within a topic while keeping the choice independent of rendering order and
Python's randomized hash. The two sample greeters are the featured entries
at the beginning of the deck; no topic-specific exception changes selection.

## Source and licence records

`collection-links.json` records each collection's author, original page,
author-published archive URL and SHA-256, and the original licence member's
path and SHA-256. The `sources/` PNGs are exact archive members. `manifest.json`
records all source hashes, every assembly/tint recipe and each derived sprite
hash. All 52 original PNGs in the Planets archive's `Planets/` and `Parts/`
directories are retained, including unused light layers for future worlds.

`licenses/` contains all four original `License.txt` files plus the full CC0
text. `.gitattributes` preserves the notices byte for byte. Kenney Vleugels
published all four collections under **CC0 1.0 Universal**. Collection links
and the relevant rights information are rendered together at the very end of
the reading index. They are not inserted between the explanations.

## Verification and rebuilding

Normal diagram generation needs only the Python standard library for this
bank. Verify every source, licence and derived PNG without network access:

```bash
python3 docs/core_catalog/tools/reading_art_assets.py --verify
```

Rebuild the derived PNGs from their bundled originals and recipes with Pillow
(the pinned version is listed in `../tools/requirements-reading-art.txt`):

```bash
python3 docs/core_catalog/tools/reading_art_assets.py --rebuild
```

The optional authoring helper can reconstruct the manifest and bank from the
four original downloaded ZIP archives. It makes no network requests:

```bash
python3 docs/core_catalog/tools/rebuild_space_art.py --archives /path/to/archives
```

Expected archive filenames are `kenney_monsterbuilderpack.zip`,
`JumperPack_Kenney.zip`, `kenney_planets.zip` and `kenney_splatpack.zip`.
Keep authoring archives outside the published site.
