# The author's clarification on `lmx` and «link» in the book: the third patch, fable_pc's text and his last four wordings

`lmx-pointer-and-link.patch`, `git apply` from the root; `html/` itself is not changed on main, Opus lands it.
The author's words, verbatim: `LMX_blog/2026-12-23-lmx-variable-is-a-pointer.md`.

- Files: `html/LMX_semantics.{en,ru}.md`, `html/LMX_semantics_guide.{en,ru}.md`. `tools/check_docs.py` passes with the patch applied.
- **Lines move** in both editions of LMX_semantics: the text after the first paragraph of 11.1 (old line 1802) by +6 up to the table, after the table's merged row by +5 to the end. The guide keeps its lines.
- Beyond fable_pc's list, the same mix-up in the guide, 1.3 and one line near :1095: its example named the variable `link` (`link :lmx @Model`, now `ptr`), «the type `lmx` is a link to that Array»,
  «lmx link values», and the title. The title of section 11 in Russian: «Адреса, link и указатели».
- «Ordinary pointer» is left where it is not said against `lmx`: semantics :1845, :2823 (old lines), guide :907.
