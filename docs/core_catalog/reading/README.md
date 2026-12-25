# Shared reading pages

The full reference and **Reading for the Curious / Занимательное чтение** point
to the same 71 bilingual topic leaves in `html/reading/`. The introduction places
the reading index immediately after LMX Commander. The index groups
the leaves into eight categories and 24 subcategories.

## Authored inputs

| Input | Purpose |
| --- | --- |
| `topics.json` | Stable topic IDs, bilingual titles, hierarchy, and mappings from source concepts and libraries. |
| `content_*.json` | Explanations, checked source passages, contextual LMX examples and meaningful figure specifications. All files have the same schema; `content_c.json` adds video frames and timing. |
| `connections.json` | Reciprocal connections, with an explanation and a section position for each direction. |
| `collection-bookmarks.json` | Additional free illustration collections linked at the end of the reading index. |
| `art/` | Original CC0 character parts, derived sprites, original licence files and checksummed provenance. |
| `index-prototypes/` | Approved full-size originals and hashes for the 16 unchanged index miniatures; these remain independent of later topic layout changes. |
| `reference_context.json.gz` | Generated record of every direct reference origin and its original related sources, including declaration provenance omitted from the reading pages. Retained source URLs and labels remain inputs on later runs. |

The optional `ru_context` and `en_context` fields introduce a quotation outside
the quoted text. A quotation can also carry a bilingual `note` with `ru` and `en` keys.
The reader sees this original commentary after the passage. When the selected
words would be an incomplete quotation, add an original bilingual
`explanation` instead. The checked excerpt stays in the source record.
The reader sees the explanation as plain prose, followed by the example in
`note`. Incorporate any necessary question or context into the explanation.
Keep commentary and cross-references outside the quoted words.

Technical terms retain their English spelling in Russian prose. In both Russian
and English, explain an unfamiliar term at its first substantive use on each
page: its meaning and role in the mechanism being described. Explain familiar
terms only when the context needs it; do not turn the prose into a glossary or
replace explanations with a list of English names. Keep definitions outside
quoted source passages. An introduction poses a concrete problem. Five sections build
the explanation, with diagrams and source passages placed where they help.

Write the Russian explanation first, then carry the same meanings, examples and
causal steps into English. An English-speaking reader still needs a new term
explained; a familiar English spelling is not an explanation. Match the depth
to the term's difficulty and role. A common term needs only enough context to
continue, while a rare term may need a concrete situation before its name.
Review the actual reading order, including connection notes, quoted passages,
figure captions and example leads: definitions that appear after their first
use do not help that first encounter.

Build the account around relevant source passages, joined by short explanations
and transitions. Preserve the distinction between a quotation, its translation
and an original explanation. Add context when a source assumes knowledge the
page has not established. Remove repeated introductions and unrelated catalogue
passages instead of introducing a new chain of terms solely to explain a detour.
Keep a passage's central condition when shortening it. Each new section should
continue a question raised by the preceding one.

Translate the selected excerpt into Russian. Keep the same boundaries in
both editions. Place original examples and explanations outside the quotation.
Use the opening words of the quotation or explanation as an inline link to
the checked source location. Leave the sentence intact. An ellipsis would
indicate an omission. Each paragraph of a direct quotation links to its
source in both editions. Source attribution
and licensing are collected after all content and navigation. The footer uses
one plain-text label and ends with one short page notice after its full source
list. Do not invent a permalink,
silently turn a paraphrase into a quotation, or copy an unrelated image merely
because it looks attractive.

Each topic has at least six diagrams and at least three short LMX examples. Figure `after_section` values place
them beside the explanation they illustrate, independently of their file number.
The SVG drawings are generated from original shapes in
`../tools/reading_illustrations.py`. Their arrows and positions express the
specific relationship in the caption. Independent inputs must converge on the
operation that uses them; they must not be drawn as stages that produce each
other. Numeric examples, sample positions and frequency ratios should agree
between related figures. Text must not be clipped or split inside a word.

Examples are contextual fragments: their lead describes supplied handles,
buffers or other inputs, the short code uses an existing operation, and the
explanation describes its result or boundary. Calls, meaningful result handling
and short calculations appear directly in the text. The `sources` and `uses`
fields preserve exact repository lines for editorial syntax and API review;
declaration sources are internal provenance. An optional **Full example** link
opens an actual program in `docs/core_catalog/examples/`, with its setup and
cleanup. Each example has one paired figure, selected by `example_id`, in the same explanation section.
These fragments do not claim to be complete executable applications. A syntax
check is recorded separately from runtime validation.

Kernel package access uses a dot at its first boundary, as in
`crypto.monocypher\crypto_aead_lock` and `math.cephes\sqrt`; descendants retain
backslashes. Package imports use `import: math.*`. Explicit `local_roots`
metadata preserves ordinary structural paths when a supplied variable shares
a package name, such as `net\layers` or `result\bestnorm`. The example validator
rejects stale package spellings without rewriting these local paths.

New source passages identify `source_kind`, the actual author and the source's
own terms. Short exact excerpts accompany original explanatory paragraphs;
the generator tracks the combined excerpt budget across new language editions.
Choose self-contained passages that explain the concept used in the LMX
example. A shared keyword alone does not justify an analogy with another
language. Set `label_words` from 1 to 8 to adjust the words linked inside
a quotation. The final list links the source titles to the same locations.
Public-domain and CC0 material must have verified provenance. A manual must
never be attributed to Wikipedia merely because older passages came from it.

Each SVG declares its own display width and height. The lettering has a fixed
physical size: Nunito Black at weight 1000, 21 px for labels and 27 px for titles. Boxes,
spacing and canvas size adapt to the measured text; the renderer never shrinks
the letters to fit a predetermined picture. The font is embedded locally as
a small WOFF subset, with a separately licensed DejaVu symbol fallback.
Each SVG carries the complete licence text for the subsets it actually embeds;
an unused fallback adds no duplicate licence payload.
All topic lettering and authored geometry are reduced to 75% of the previous
sizes, including the large teaching glyphs in typography, Unicode and arithmetic
diagrams. Letters are measured and laid out at these sizes, without a text
transform. The complete ink bounds of every multiline caption must fit its
panel, including captions drawn separately from a rectangle. Captions inside
round nodes are centred by their ink bounds and checked against the circle's
inner edge. A wide caption spanning adjacent highlighted cells is checked
against their complete band. Multiple labels in one panel keep their authored
order. Canvas dimensions follow the resulting content; space for unchanged
decorations can make their reduction smaller than
25%.
The canvas (`#7ca5ca`) and teal, gold, sage and lavender panels are sampled from
the approved mockup. Text uses a foreground colour chosen for its background; dark numeric cells
use a light foreground.
Preserve meaningful distinctions such as signal traces and barcode modules.
The reader and standalone preview use intrinsic image dimensions when there is
enough room. On a narrow screen, a diagram scales down proportionally to the
available line width, preserving its aspect ratio and keeping the whole
relationship visible. The authored font sizes and SVG geometry stay unchanged.
Printing may scale a diagram to the paper width.

Each illustration has two to seven very small decorations, mixed from
at least two of the four collections, in unused space. At least two are friendly
characters; the remaining places can hold planets and other details. The bank contains 262 distinct
decorations, including all ten original finished planets; no animals are used.
Their actual dimensions are unchanged: each is 30 px high, with its original
aspect ratio. Compact topic layouts can move the decorations to free space,
but must not shrink, stretch, clip or replace them.
Individual sprites share the selection pool proportionally, so a small source
pack is not repeated on every page. A topic does not repeat a character across
its figures. Stable seeds keep both language editions consistent and
prevent regeneration from randomly rearranging the cast. Across the topic
figures each count occurs equally often. Characters do not encode data values
and must not obstruct labels, arrows or meaningful shapes.

`../tools/reading_teasers.py` uses one approved topic diagram for each of the
eight index categories, in each language. Its full-size original is pinned in
`index-prototypes/`; the manifest records the source revision and hashes of both
the original and its miniature. Only the original SVG display dimensions are
halved; its complete drawing, lettering, characters and viewBox are retained.
The 16 published index images therefore remain byte-for-byte unchanged when
topic lettering and geometry are reduced. The index adds no caption. A miniature
can still scale down to fit a narrow screen, just like a topic diagram.

## Navigation

Every incoming reference location has a permanent document-and-anchor address.
Full-help pages keep their method anchors; compact cards also have stable
`reading-method-…` anchors. Both ends of each topic contain all reading parents.
The complete documentation parent list appears only at the
bottom, before sources and rights. Long lists are collapsed with the existing
reader's supported `details` markup; every link is still present in the source
and DOM.

The same **Related materials (N) / Связанные материалы (N)** dropdown appears
at the very beginning of each topic and again in its source footer. Both copies
retain the useful external articles, documentation and actual example sources.
Direct adapter/declaration URLs are omitted from both displayed lists and their
counts. The complete URLs and labels remain in `reference_context.json.gz` as
internal provenance; regeneration cannot lose them. Full method-help backlinks
remain in the documentation-parent navigation. The top copy contains links only.

The reader's navigation panel already tracks the actual arrival location.
These permanent links do not depend on history, session storage, a referrer,
or an extra context parameter.

Connections are stored once as undirected pairs. Each side has its own
explanatory sentence and a `[link label]` placeholder. Generation produces both
directions, adds an explicit `reading-connection-…` anchor at each explanation,
and includes those peer pages in both reading-parent lists. Cross-category
connections follow an actual dependency in the explanation, such as sampling
in audio or allocation in a tile map.
Explain the reason for the connection in both directions. A new linked term
still needs enough local meaning for the reader to decide whether to follow it.
When sections move or change their focus, review existing connection positions
along with new links; a relevant peer page can still be introduced too early.

## Rebuild and verify

From the repository root:

```bash
python3 docs/core_catalog/tools/reading_art_assets.py --verify
python3 docs/core_catalog/tools/build_reading_pages.py --write
python3 docs/core_catalog/tools/build_reading_pages.py --check
python3 docs/core_catalog/tools/validate_reading_pages.py --root .
python3 tools/build_site_index.py --refresh-sitemap
```

`--write` changes the related-reading blocks in place. It leaves reference
explanations, code and examples intact. It writes the leaves, both index
pages, SVG diagrams, entry links and deterministic receipts. Normal help
generation and compact-card generation also assign the same reading topics,
so they do not restore the former external-link lists.

The context collector checks 33,256 methods in two editions and two reference
presentations: 66,512 full-help blocks plus 66,512 compact-card blocks. It keeps
all original source links and labels in the retained context. The topic pages
show the useful related materials while keeping direct declaration sources
internal; each topic still links back to its complete method-help parents.
`--capture-context` can capture that evidence separately before a migration;
ordinary regeneration already merges the retained context with current records.

`generation.json` pins authored inputs and generated outputs. The separate
`bindings/verification/reading_projection.json` receipt records the scoped
reference transformation. It updates the relevant help hashes while preserving
binding contracts and historical source-scan evidence. It does not claim a new
header extraction, implementation scan, runtime test or full help render. The
ordinary full-render check remains separate and strict.

The tree validator checks every incoming edge, reading parents at both ends,
complete documentation parents at the bottom, both related-material lists,
reciprocal cross-links, hierarchy coverage, retained context, filtered displayed
sources, inline links in each quoted paragraph, local targets and SVG syntax. A visual pass must also
check actual rendered diagrams after a meaningful drawing change. The validator
also checks exact half-size copies of the pinned index originals, complete
caption containment, paired examples, all 262 decorations,
two-to-seven decorations per main figure and identical selection in both
language editions. Video sources for H.264, MPEG-1 and WebM lead to the video
topic; audio coding retains its own page.

## Examples and figures shared with other chapters

The twelve examples in `../examples/reading_measurements.lm2` share the entry
`ReadingMeasurements.run()`. The eighteen examples in `../examples/reading_offsets.lm2`
use `ReadingOffsets.run()`. Both methods return zero if all answers agree.
Failure indices start at one in the order shown in each method. Each
article links to its own method so readers can check the calculation or
change an input. Keep each displayed body identical to the linked method.

The operators, semantics and textbook use the same layout engine. Their
artwork is independent of the six original illustrations per reading topic.
Edit `../tools/build_lesson_figures.py` and keep the corresponding Markdown
image descriptions in sync. From the repository root, run

```bash
python3 docs/core_catalog/tools/build_lesson_figures.py --write
python3 docs/core_catalog/tools/build_lesson_figures.py --check
```

The check compares all assets in `html/figures` with a fresh rendering,
checks the placement of every illustration and verifies the embedded
bounds, fonts, alternative text and artwork credits.

## Standalone preview

For a single-file reading copy, run:

```bash
python3 docs/core_catalog/tools/build_reading_preview.py --output reading-preview.html
```

Generation requires Python `fonttools` for deterministic local font subsets;
`../tools/requirements-reading-art.txt` pins the tested version.
Normal generation does not need network access or Pillow. Pillow is needed only
to rebuild the derived CC0 sprites from their bundled original parts (tested
with Pillow 13.0.0).

The preview embeds the SVG drawings and retains local links between topics.
It puts all topic bodies first, then all source lists, then article attribution
and one final page notice. Links stay in the opening words of each passage. The same related-material dropdown appears at each topic's beginning
and in its source group at the end of the combined document.

## Rights

New reading explanations, translations, organisation and illustrations are
available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Wikipedia passages retain attribution to the article contributors and links to
their revision history. Changes and translations are identified in each footer.
The teaching shapes are original; index miniatures reproduce those same figures.
The small characters and worlds come from Kenney's Monster Builder Pack,
Jumper Pack, Planets and Splat Pack under
CC0. Original licences and source hashes are in `art/`; collection links and
the additional free-art bookmarks appear only in the reading index's final
source-and-rights section. Nunito remains under SIL OFL 1.1, and the
DejaVu symbol font retains its own Bitstream Vera / DejaVu licence. Font
notices accompany the embedded subsets inside the standalone SVG files.

External manuals, DevDocs entries, repository source code and the rest of LMX
retain their own licences. A related link does not relicense the linked work.
Generator code follows the repository's code licence; the CC BY-SA notice
applies to the reading content and artwork described here.
