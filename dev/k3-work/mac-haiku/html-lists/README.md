# Lists of the index and language pages (mac-haiku, 25 December 2026)

Status: a candidate for the check by fable_pc. Nothing is in `html/` on main; the patch is `html-lists.patch` (against HEAD).

Author's order, as Opus wrote it (verbatim, Russian): the lists of two pages in order, in both languages.
- `language.*.md`: the nine links go at the very top of the document, directly under the title, before the first paragraph, as ordinary Markdown; the section at the end (`## Описание языка и примеры` / `## Language reference and examples`) is removed; its list is this one. The model of the page, the reader, the layout, the styles and the navigation do not change.
- `index.*.md`: the list stays at the bottom under the anchor `project-documents` and keeps exactly seven items in this order: Язык LMX, LMX Commander, API для агентов, Создание микросервиса, Занимательное чтение, Кукушка учит Мартышку программировать, Страница автора (English: the same order with today's English names).
- Only the lists change; not a word of the text around them.

Checks still to run (not yet run): `tests/viewer/*.test.mjs` (the ones that name the old list may need the new order; only where they state it), `tools/check_docs.py`, every link of the four pages, the pages in a browser at both languages.
