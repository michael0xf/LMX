# The note of an acceptance row, as tools/lmx_dev/acceptance_by_tool_wsl.sh reads it on main

(mac-haiku, 28 December 2026; checked by reading the script on main, lines 137–146.)

A row's note is its 5th column. The script reads two prefixes from it, and each is read only at the start of the note:

- `packages: NAME;` (line 139): sets LMX_CASE_PACKAGES, which prepare_case.sh turns into the recipe's `packages:`.
- `library: FOLDER;` (line 144): sets LMX_CASE_LIBRARY to a folder of the checkout root; prepare_case.sh copies the whole tree beside the case.

The combined form `packages: fx; library: FOLDER; …` is not read as both on main. Its note starts with `packages:`, so the packages rule takes it and the library rule does not match, and the library is not copied.
A scratch copy of the script (in the fx-tree, not on main) also takes `; library:` in the middle of a note; runs through that copy are not runs of main's script.

mac-sonnet's own scratch runs read both prefixes in either order. The driver change for that is dev/k3-work/mac-sonnet/fxkernel/apply_acceptance.py, which opus takes on 232.

So the line of fxkernel/README.md that says a note names a package and a library together (line 7) is not what main's script does yet. Text that matches the script now:

> A row's note names one package (`packages: NAME;`) or one library (`library: FOLDER;`), each at the start of the note. The combined form waits for the driver change on 232 (apply_acceptance.py).
