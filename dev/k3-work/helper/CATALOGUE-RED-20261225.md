# Catalogue tests: red table (helper, 25 December 2026, final)

Folder `docs/core_catalog/tools` on main at `2a4a429b3` (after `0f1593ebb`, the branch removal). One run per file, both interpreters.

| interpreter | files | ran | red | passed |
| --- | --- | --- | --- | --- |
| `.venv/lmx-dev` | 49 | 476 | **30** | 446 |
| `.venv/site` (has fontTools) | 49 | 509 | **26** | 483 |

History of the lmx-dev count: 44 red at the start (475 ran, before any edit); 35 after the first commits; 31 after the rulings; 30 after the author's patch `3a4589019` (her rewritten refresh test); still 30 after `0f1593ebb`, which changes no test. `ran` includes four import placeholders (one per fontTools file).

## Red now, all of the environment or of Windows

| file | red | cause | sort |
| --- | --- | --- | --- |
| test_argument_documentation.py | 16 | fixtures in no commit (`third_party/lmx_c99_compact/vendor/example/api.c`) | (3) environment |
| test_worked_examples.py | 4 | `docs/core_catalog/examples/sample.c` in no commit | (3) environment |
| test_argument_preprocessed_documentation.py | 1 | `vendor/sample/api.h` in no commit | (3) environment |
| test_argument_semantics.py | 1 | git object `43981fc...` absent from this clone | (3) environment |
| test_implementation_help.py | 4 | Windows path separators: `Invalid implementation repository path` (three ERROR, one FAIL) | (2) Windows only |
| test_build_reading_pages.py, test_lesson_figures.py, test_reading_art_layout.py, test_reading_space.py | 1 each | `fontTools` missing from `.venv/lmx-dev`; all four green under `.venv/site` (12, 8, 10, 7 tests) | (3) interpreter |

Totals, lmx-dev (30 red): (1) today's rule 0; (2) Windows only 4; (3) environment 26 (21 fixtures in no commit, the git
object, the four fontTools). Under `.venv/site` (26 red): 21 + the git object + the four Windows tests.

## Mended, by commit

| commit | what | effect |
| --- | --- | --- |
| `4cb9a6e2a` | refresh alias test: `changed == 4` kept by one stated difference (the default choice names cephes, so the public `sqrt` line is rewritten) | the count is now a real rewrite |
| `170641723` | native type fixtures lose the `api:` wrapper (her patch `d7c6df59a` takes a file's first component from the file); the expectation `api\demo\Args` stays | 2 red → 0 |
| `244a5e38d` | namespace fixture written as bytes: a Windows setup fault (`write_text` gives CRLF; the reader's `#define` pattern does not take `\r`) | 1 red → 0 |
| `c6c2903d0` | implementation expectations brought to the tool's form, older than 25 December (`line :int`, `kind :[]char`, `viewerEn` and `viewerRu :[]char`, all through `text_field`, unchanged by her patch) | 1 red → 0 (the four Windows ones stay) |
| `3a4589019` (Astra's patch, the author's order) | the refresh alias test file rewritten: the group test on the real math rows, and `test_partial_index_cannot_remove_a_shared_type_head` (a shared head is refused by name); my hand-written group test went with it | 1 red → 0 |
| `0f1593ebb` | the unreachable group branch of `alias_positions` removed (19 lines out, 7 in; `refresh_binding_aliases.py` only); Astra's tests stay green, 8 of 8 | no change in the count |

Not mended, by decision: the four Windows path-separator tests; the 21 fixtures in no commit; the git object; the
fontTools interpreter (fable_pc's rulings). Outside this folder: the untracked `dev/pointer_forms` folders (126 and 40), left
as they are on Opus's word.

## Her patch and the older lines

- `test_native_type_table` (2): **her patch**, by this line of `d7c6df59a`, `native_type_table.py`:
  `-    locations = source_locations(text)` / `+    locations = source_locations(text, source_file)`.
- `test_implementation_help` `line :int` / `kind` / `viewer` expectations: **older**; `text_field` and the renderer wrote
  the single forms at `01826ee99`, before her patch.
- `test_source_implementation_namespaces`: **older**, and Windows only (CRLF of the fixture).
- `test_refresh_binding_aliases`: my group test asked for a hand-written group; the tool refuses it by name, on purpose.
  Astra's rewrite (`3a4589019`) replaced that test; the unreachable branch went with `0f1593ebb`.
