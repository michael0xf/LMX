# The ten first new rows of f15eab394 on Windows, and sodium's advapi32 (haiku, 24 December 2026)

Rows: `names.txt` (bigint_signs, bigint_add_sub, bigint_mul, bigint_divide, bigint_compare, bigint_unary_place, bigint_int_beside,
bigint_methods, bigint_power, sodium_vectors) and their rows of the table in `win-table-w10.tsv`.

## Results

- Linux, the driver with the shared tool (COMMIT f15eab394) on the tree of f15eab394: 10 of 10 PASS. The package of sodium is the one in
  `lmx-dev/libraries/sodium` (this folder's copy). On Linux no win row, no folder row and no libraries row of it is read
  (`packages_write` with machine linux: 0 such rows).
- Windows, `win_packages_build.sh` (the pinned win32 TinyCC, the win switches of the kernel recipe, the package rows taken for machine win):
  the nine bigint rows: 9 of 9 exit 0 and PASS on this machine (their packages: numbers, which name the decNumber and LibBF folders).
- sodium_vectors on Windows, with the vendor sources UNTOUCHED (both `#pragma comment(lib, "advapi32.lib")` lines are in the copy): the win32
  build exit 0; the run exit 0, PASS; its output (empty) equal to Linux's.

## What sodium needs on win32, and why it is in the package

- `utils.c` includes `<wincrypt.h>` and uses no name from it: `include-win/wincrypt.h` is empty, with its reason (`win.include=./include-win`).
- `RtlGenRandom` (= `SystemFunction036`) of advapi32 is the one function libsodium takes from advapi32; `sysrandom` and `internal_random` declare it
  themselves. `advapi32.lib.def` (LIBRARY advapi32.dll, EXPORTS SystemFunction036) is in the package; `win.libraries=advapi32.lib`.
- The name matters: the pinned win32 TinyCC finds a library's `.def` in the `-L` folders by the name the pragma gives, `advapi32.lib`, so the
  file is `advapi32.lib.def`. Checked with the pinned TinyCC: pragma plus a `-L` folder holding `advapi32.lib.def` links (exit 0, the import of
  SystemFunction036 is in the exe); `advapi32.def` in the same folder does not (the pragma asks for `advapi32.lib.def`); no folder, no link.
- `packages-folder-row.diff` (for Opus, who lays it in with the package): packages.sh writes ONE `folder` row, the package's own folder, before
  the `libraries` row of a library that has its `NAME.def` beside the package; packages_apply turns it into `-L<folder>`. The same diff adds one
  test per case to `tools/lmx_dev/tests/test_packages.py`, in the style of its others. Unit tests of test_packages.py (Git Bash, the venv python):
  with the patch 25 of 25 OK; without it the three new tests fail (`python -I -B -m unittest discover -s <tests> -p test_packages.py`).
- The link without the pragma was checked too: `-L<package> -ladvapi32.lib` alone links (exit 0).

## Not in the shared tree

- `packages-folder-row.diff` (packages.sh and its test) and the package files go in together, by Opus.
- `packages-sh-link.diff` (the earlier `link` row) is superseded by it and removed.
