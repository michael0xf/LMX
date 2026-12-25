# Catalogue tests: red table (helper, 25 December 2026)

Folder `docs/core_catalog/tools`: 49 files, 475 tests. Each file run once with the project's `.venv/lmx-dev`.
Now: **35 red in 12 files**. The four fontTools files pass under `.venv/site` (12, 8, 10 and 7 tests OK); with that
interpreter the count is **31 red**. Nothing was fixed in this table except what fable_pc ruled: the refresh alias test
(commit `4cb9a6e2a`, one stated difference) and the commit before it.

"Her patch" is Astra's commit `d7c6df59a` ("Use the included file as the package root"); `01826ee99` is the commit before
Astra's first patch `063a7e7ca`.

| file | red | first line of each kind | sort | red before her patch? | cause and evidence |
| --- | --- | --- | --- | --- | --- |
| test_native_type_table.py | 2 | TypeTableError: Registered DATA is absent: api\demo\Args | (1) today's rule | no: the key was `api\demo\Args` before | her patch, by this line of its diff (`native_type_table.py`): `-    locations = source_locations(text)` / `+    locations = source_locations(text, source_file)`; with the file `bindings/api.lm2` the first component is the file stem (`api\api\demo\Args`), and the fixture text starts with an `api:` group |
| test_implementation_help.py | 4 | ValueError: Invalid implementation repository path: 'third_party\\lmx_c99_compact\\vendor\\demo\\inspect.c' | (2) Windows only | yes | Windows path separators (3 ERROR, 1 FAIL) |
| test_implementation_help.py | 1 | AssertionError: 'int: line := 7' not found (text has `line :int 7`) | (3) something else | yes: older | at `01826ee99` the renderer already wrote `line :int` (`build_library_help.py:216`), and the test expected `int: line := 7` (`test_implementation_help.py:144`); her patch did not change that rendering line |
| test_source_implementation_namespaces.py | 1 | AssertionError: Lists differ: [] != [('lmx_ea_memcpy', 'memcpy')] | (2) Windows only | yes: older | neither the module (last changed `99262ab7c`, 8 Dec), the test nor `extract_inventory.py` is in her patch; the test writes its files with `write_text`, which gives CRLF on Windows, and the module's `#define` pattern does not accept `\r` (checked: the LF text matches, the CRLF text does not) |
| test_refresh_binding_aliases.py | 1 | ValueError: Indexed alias does not match its source: math.a (test_group_removal_...) | (3) something else | not determined from the text | the check (`refresh_binding_aliases.py:72`) is the same before and after her patch; the writer `compact_aliases` returns its lines unchanged (identity at `01826ee99` too), so the shared head the test removes is not produced; decision with fable_pc |
| test_argument_documentation.py | 16 | ValueError: Source differs from pinned revision fixed-source-revision: third_party/lmx_c99_compact/vendor/example/api.c | (3) | yes | the file is in no commit (`git log --all`: never added, never deleted) |
| test_argument_preprocessed_documentation.py | 1 | ValueError: Source differs from pinned revision exact-revision: third_party/lmx_c99_compact/vendor/sample/api.h | (3) | yes | the same: never committed |
| test_worked_examples.py | 4 | ValueError: Expected UTF-8 source with LF endings: docs\core_catalog\examples\sample.c | (3) | yes | the same: never committed |
| test_argument_semantics.py | 1 | CalledProcessError: git show 43981fc...:third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in | (3) | yes | the git object is not in this clone |
| test_build_reading_pages.py | 1 | ImportError: No module named 'fontTools' | (3) | yes | the interpreter; passes under `.venv/site` (12 tests OK) |
| test_lesson_figures.py | 1 | ImportError: No module named 'fontTools' | (3) | yes | the interpreter; passes under `.venv/site` (8 tests OK) |
| test_reading_art_layout.py | 1 | ImportError: No module named 'fontTools' | (3) | yes | the interpreter; passes under `.venv/site` (10 tests OK) |
| test_reading_space.py | 1 | ImportError: No module named 'fontTools' | (3) | yes | the interpreter; passes under `.venv/site` (7 tests OK) |

## Totals

- (1) today's rule: **2** (her patch: the file-root rule, `native_type_table.py`).
- (2) Windows only: **5** (4 path separators in test_implementation_help, 1 CRLF line ending in the namespace test).
- (3) something else: **28** = 21 fixture files no commit has ever contained, 4 fontTools (green under `.venv/site`),
  1 git object absent from this clone, 1 expectation older than the renderer (`int: line := 7`), 1 group test of
  the refresh alias file (its shape: no shared head is written).

## The three checks

1. `test_implementation_help`, `int: line := 7` against `line :int 7`: **older**, by `build_library_help.py:216` at `01826ee99`
   (the renderer already writes `line :int`) and `test_implementation_help.py:144` at the same commit.
2. `test_native_type_table`, `Registered DATA is absent: api\demo\Args`: **her patch**, by this line of `d7c6df59a`
   in `native_type_table.py`: `-    locations = source_locations(text)` / `+    locations = source_locations(text, source_file)`.
3. `test_source_implementation_namespaces`, `[] != [('lmx_ea_memcpy', 'memcpy')]`: **older**, by the module
   `source_implementation_namespaces.py` (last changed `99262ab7c`, 8 December) and the test being outside her patch; the
   mechanism is the CRLF line ending of the fixture (`write_text`, test line 40), which the module's `#define` pattern does not take.

## The refresh alias file (fable_pc's ruling, items (a) and (b))

- (a) `changed == 4` kept by one stated difference (the default choice names cephes): commit `4cb9a6e2a`; PASS.
- (b) the group test is not rebuilt: `compact_aliases` returns the two lines of one signature unchanged, and it did so
  before her patch as well. The two lines the writer makes for the fixture's sdl aliases:
  `sdl_sqrt :@math.sdl\SDL_double_x @(math.sdl\case\double\x\sqrt)` and `sqrt :@math.sdl\SDL_double_x math.sdl_sqrt`.
  The writer makes no shared head, so the test asks about a form the tool does not write. Decision with fable_pc.

Helper: dev/k3-work/helper (this file); the test changes are on main as commit `4cb9a6e2a`.
