# partial: the one expression in round brackets becomes square brackets (for mac-opus; the author's answer of fable_pc: «1- да поменяй»)

`partial(F, (5))` → `partial(F, [5])`, and `prefix := (5)` → `prefix := [5]`. Only the kind `one` changes (classification of partial_places.py):
the single expression in round brackets as the last argument of `partial`. Not changed: `()` (empty), `(2 3)` (several), anything else.

## Numbers (`partial(` calls in html/ and docs/spec at HEAD, 100 files, 287 calls)

| kind | HEAD | now |
| --- | ---: | ---: |
| one (round brackets) | 221 in 72 files | 196 in 57 files |
| square (after the change) | 0 | 25 |
| several `(2 3)` | 21 | 21 |
| empty `()` | 16 | 16 |
| other | 29 | 29 |

Changed now (uncommitted in the shared checkout, for mac-opus to commit with html/ and docs/spec): 25 places in 15 files, plus 2 places in
`provenance/semantics-book.md` (the source of `docs/spec/LMX_semantics.{ru,en}.md`). The full list with the old and new text: `changes.tsv`.

- hand-written, changed: `html/LMX_semantics.{en,ru}.md` (1 place each), `html/textbook/textbook.ru.md` (4), `html/textbook/Kukushka_Martyshka.lmx`
  (4), `html/textbook/Kukushka_Martyshka.md` (5), `docs/spec/patterns/LMX_Fn_Receivers/{API.md,LMX_Receivers.lmx,tests/adapter_semantics.lmx}`
  (1 each: the library's files, as examples asked), `docs/spec/validation/grouping_review_20261124.json` (1; no writer found).
- generated, changed at the source and regenerated: `docs/spec/LMX_semantics.{en,ru}.md` (1 place each) from `provenance/semantics-book.md`
  (2 places, RU and EN bodies) by `tools/build_semantics.py`. Its check (`build(check=True)`) passes after the regeneration: 39 chapters.
  `provenance/semantics-inventory.json` is unchanged.
- pattern group 05, changed at the source and regenerated: `docs/spec/patterns/05_cloud_and_resilience/patterns.json` (1 place), its page
  `039_retry_comparision.md` and listing `examples/lmx/039_retry.lm3` (written by `docs/spec/patterns/tools/refresh_group_publication.py`
  functions, after proving that they reproduce HEAD: 58 outputs, 0 mismatch). The English page `039_retry_comparision.en.md` is not written by
  that generator (it writes only the `.md` pages), so it is edited directly (1 place).

## Not changed: 196 places in 57 files, and why

- Groups 09 and 10 (`docs/spec/patterns/09_functional_computation/*`, `10_algorithms/*`): not in the scope of
  `refresh_group_publication.py` (it reads `0[1-8]_*/patterns.json` only) and no template exists for them in `provenance/pattern-pages/`
  (only groups 01–08 have one). No other writer found. Their `patterns.json` sources (45 + 5 places) and their pages are left at HEAD.
- The comparison folder `docs/spec/comparision/*` (SBCL, haskell, julia, perl and the shared JSON files): its own tools write them
  (`SBCL_comparison/tools/rebuild.py`, `rebuild_implementations.py`, `build_expression_review.py`, `check_workflow_sources.py`, …). They have no
  check mode and rewrite many files, so they were not run; the direct edits made earlier were reverted.
- `docs/spec/patterns/validation/statistics_20261122.json` (15 places): written by `docs/spec/patterns/tools/refresh_statistics.py`
  (not run; no check mode seen). Reverted.
- `docs/spec/patterns/LMX_examples_and_analogies.ru.md` (2 places): quotes the H03 code, so it follows H03. Reverted.

Why the whole generator was not run: at HEAD `refresh_group_publication.py --check` reports out-of-date pages in groups 03, 04 and 06
(not my change); a full write would rewrite them. This is for the owner of the generator to look at.

## How it was done (scripts in this folder)

- `partial_one.py` — the change (count mode without `--write`; `--write FILE...` changes the named files; a second run changes nothing).
- `verify_partial.py` — compares each working file with HEAD: same length, and the only different characters are the two brackets of each
  `one` place; JSON still parses; writes `changes.tsv`. Last run: exit 0, 15 changed files, 25 places, 50 characters.
- `regen_group05.py` — group 05 through the generator's functions (see above).
- `revert_generated.py` — returns a file to HEAD only when the only difference is those brackets (used for the comparison and statistics files).
- `phrases.py` → `phrases.tsv` and `PHRASES.md` — the phrases «в скобках», «группа», «in parentheses», «a group» near a changed example:
  none, except the word «parentheses» in `grouping_review_20261124.json`, which is not about partial. `PHRASES.md` shows the two English
  half-phrases whole (spec 4378–4385 and the book at 2833) and the textbook block around :1165, where there is no English sentence.
- `sources_of_changes.py` → `sources.tsv` — for each changed line, the other tracked files that hold the same line at HEAD (this is how the
  copies in `tests/doc_examples/src` and the generated pages were found).
- `astra-web-one-places.tsv` — the 23 one-places in `dev/k3-work/astra-web/books`, listed read-only for examples; that folder is not changed here.

Nothing is committed. Only the files named above are changed in the working tree, and only at the places of `one` (verified).
