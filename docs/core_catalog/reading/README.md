# Shared reading pages

The full reference and **Reading for the Curious / Занимательное чтение** point
to the same 70 bilingual topic leaves in `html/reading/`. The introduction places
the reading index immediately before its final author link. The index groups
the leaves into eight categories and 24 subcategories.

## Authored inputs

| Input | Purpose |
| --- | --- |
| `topics.json` | Stable topic IDs, bilingual titles, hierarchy, and mappings from source concepts and libraries. |
| `content_a.json`, `content_b.json` | Explanations, checked source passages and meaningful figure specifications. Both files have the same schema. |
| `connections.json` | Reciprocal connections, with an explanation and a section position for each direction. |
| `reference_context.json.gz` | Generated record of every direct reference origin and its original related sources. Retained source URLs and labels remain inputs on later runs. |

Technical terms retain their English spelling in Russian prose. Explain an
unfamiliar term at its first use; do not replace explanations with a list of
English names. An introduction poses a concrete problem. Three sections build
the explanation, with diagrams and source passages placed where they help.

Russian source passages translate complete selected paragraphs. The English
edition distinguishes its newly written explanation from a short exact excerpt.
Each passage has an immediate link to the checked source location, using either
a revision and section or a text fragment. Source attribution, translation notes
and licensing are collected at the end of the page. Do not invent a permalink,
silently turn a paraphrase into a quotation, or copy an unrelated image merely
because it looks attractive.

The SVG drawings are generated from original shapes in
`../tools/reading_illustrations.py`. Their arrows and positions express the
specific relationship in the caption. Independent inputs must converge on the
operation that uses them; they must not be drawn as stages that produce each
other. Numeric examples, sample positions and frequency ratios should agree
between related figures. Text must not be clipped or split inside a word.

## Navigation

Every incoming reference location has a permanent document-and-anchor address.
Full-help pages keep their method anchors; compact cards also have stable
`reading-method-…` anchors. Both ends of each topic contain all documentation
parents and all reading parents. Long lists are collapsed with the existing
reader's supported `details` markup; every link is still present in the source
and DOM.

The reader's navigation panel already tracks the actual arrival location.
These permanent links do not depend on history, session storage, a referrer,
or an extra context parameter.

Connections are stored once as undirected pairs. Each side has its own
explanatory sentence and a `[link label]` placeholder. Generation produces both
directions, adds an explicit `reading-connection-…` anchor at each explanation,
and includes those peer pages in both permanent parent lists. Cross-category
connections follow an actual dependency in the explanation, such as sampling
in audio or allocation in a tile map.

## Rebuild and verify

From the repository root:

```bash
python3 docs/core_catalog/tools/build_reading_pages.py --write
python3 docs/core_catalog/tools/build_reading_pages.py --check
python3 docs/core_catalog/tools/validate_reading_pages.py --root .
python3 tools/build_site_index.py --refresh-sitemap
```

`--write` changes the related-reading blocks in place, leaving the surrounding
reference explanations and examples intact. It writes the leaves, both index
pages, SVG diagrams, entry links and deterministic receipts. Normal help
generation and compact-card generation also assign the same reading topics,
so they do not restore the former external-link lists.

The context collector checks 33,256 methods in two editions and two reference
presentations: 66,512 full-help blocks plus 66,512 compact-card blocks. It keeps
all original source links and displayed labels at the ends of the topic pages.
`--capture-context` can capture that evidence separately before a migration;
ordinary regeneration already merges the retained context with current records.

`generation.json` pins authored inputs and generated outputs. The separate
`bindings/verification/reading_projection.json` receipt records the scoped
reference transformation. It updates the relevant help hashes while preserving
binding contracts and historical source-scan evidence. It does not claim a new
header extraction, implementation scan, runtime test or full help render. The
ordinary full-render check remains separate and strict.

The tree validator checks every incoming edge, both complete return-link sets,
reciprocal cross-links, hierarchy coverage, source retention, source links after
each quoted paragraph, local targets and SVG syntax. A visual pass must also
check actual rendered diagrams after a meaningful drawing change.

## Rights

New reading explanations, translations, organisation and illustrations are
available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Wikipedia passages retain attribution to the article contributors and links to
their revision history. Changes and translations are identified in each footer.
The diagrams are original; no Wikipedia or other third-party image was copied.

External manuals, DevDocs entries, repository source code and the rest of LMX
retain their own licences. A related link does not relicense the linked work.
Generator code follows the repository's code licence; the CC BY-SA notice
applies to the reading content and artwork described here.
