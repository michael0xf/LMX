# The ten first new rows of f15eab394 on Windows (haiku, 24 December 2026)

Rows: `names.txt` (bigint_signs, bigint_add_sub, bigint_mul, bigint_divide, bigint_compare, bigint_unary_place, bigint_int_beside,
bigint_methods, bigint_power, sodium_vectors) and their rows of the table in `win-table-w10.tsv`.

- Linux, the driver with the shared tool (COMMIT f15eab394) on the tree of f15eab394: 10 of 10 PASS. The sodium row runs with the package
  of `lmx-dev/libraries/sodium` as it is in this folder; the package's Linux rows name no win row and no link row (checked with
  packages.sh on linux: 0 lines).
- Windows, `win_packages_build.sh` (the pinned win32 TinyCC, the win switches of the kernel recipe, the package rows taken for the machine win):
  the nine bigint rows: 9 of 9 exit 0 and PASS on this machine (their packages: numbers, which name the decNumber and LibBF folders).
- sodium_vectors on Windows: exit 0, its output (empty) equal to Linux's. It was built with the win row of the package: `win.defines`,
  `win.include=./include-win` (an empty wincrypt.h with its reason), `win.libraries=advapi32` read as the link input `advapi32.def`.
  Two things are NOT in the shared tree and were used in the test only:
  1. `packages-sh-link.diff`: packages.sh must take a library's `.def` beside the package as the link input (a `link` row, added to LIBS).
     Without it `win.libraries=advapi32` gives `-ladvapi32`, and the pinned TinyCC has no advapi32 library.
  2. The `#pragma comment(lib, "advapi32.lib")` lines of `randombytes_sysrandom.c` and `randombytes_internal_random.c` were removed in the
     TEST COPY only. Without that, the build stops with `tcc: error: library 'advapi32.lib' not found`. Tested: the pragma finds no file of the
     package (advapi32.def, or a file named advapi32.lib, in a -L folder, in an -I folder, or in the current folder).
     This needs a decision: remove the two vendor lines, or give the pinned win32 TinyCC an advapi32 import library in its rt/lib.
