# The library of a case: LMX_CASE_LIBRARY and the note `library: FOLDER;` (mac-haiku, 27 December 2026)

Asked by examples, through opus: a case needs a library beside its sources. The change is a patch, not applied in `tools/`:

- `library-support.patch`: two files of `tools/lmx_dev`: `prepare_case.sh` (the variable `LMX_CASE_LIBRARY=<folder>`) and `acceptance_by_tool_wsl.sh` (the table note `library: FOLDER;`, the folder from the checkout root; it sets the variable for the row, as `packages: NAME;` sets the packages).
- Apply from the checkout root: `git apply dev/k3-work/mac-haiku/case-library/library-support.patch` (`git apply --check` passed on 27 Dec; nothing applied).
- Behaviour: the whole tree of the folder, subfolders too (`regex/`), is copied to `<sources>/lmx_library`. The library is not a package: the recipe does not name it. A folder that does not exist exits 2.
- Test: `sh dev/k3-work/mac-haiku/case-library/test_library.sh` (writes into build/mac-haiku/case-library-test). On 27 Dec all six checks passed: `sources/lmx_library/public.lmx` and `regex/operations.lmx` exist for `docs/spec/patterns/LMX_Fn_Receivers/src`; the recipe names no packages; nothing is copied without the variable; a missing folder exits 2; the note gives the folder from the checkout root.
- The copies `prepare_case.sh` and `acceptance_by_tool_wsl.sh` here are the changed files themselves; the patch is their diff against `tools/lmx_dev`.
