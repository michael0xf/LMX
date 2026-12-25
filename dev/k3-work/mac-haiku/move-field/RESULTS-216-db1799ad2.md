# moveField on kernel 216 (db1799ad2): the 17 cases (mac-haiku, 25 December 2026)

What was run:
- Kernel: `lmx-dev/kernel-3` at `db1799ad2`, taken from `git archive` into `build/mac-haiku/k216/root`. The Mac overlay (`dev/k3-work/mac/kernel-3`) is not laid: on kernel 215 it broke the generations.
- Generations (`sh dev/k3-work/mac/mac_generations.sh`, output `build/mac-haiku/k216/gen`): exit 0; products 3 and 4 give the same C (`GENERATIONS EQUAL`); the tool is `build/mac-haiku/k216/gen/3/lmx`.
- Cases: rows `move_field_01` to `move_field_17` of `tools/lmx_dev/acceptance_cases.tsv` at `db1799ad2`. Each case runs with its kernel and tests, through `alone-216/alone216.sh` and `alone-216/count17.sh` (the kernel 215 scripts with the paths changed). One slot, through `window.py`.
- Raw output, not in git: `build/mac-haiku/k216/count17.out` (17 lines), `build/mac-haiku/k216/own/on/<case>/` (the translated C, the binary, the translator output).

Columns of `RESULTS-216-db1799ad2.tsv`:
- `expected (table, kernel 216)`: the table's expected exit (`0`, `16`, or `refused:11`).
- `methods left to the interpreter`: how many methods of the case the interpreter ran; 0 would mean it checked nothing.

Result:
- `01`–`06`, `13`, `15`–`17` (10 cases): value 0, as expected.
- `07`–`12` (6 cases): refused with the same words as the table's note. The table expects exit 16. This run does not show exit 16: the wrapper that `own_count` builds prints `RESULT ... refused` and exits 0. The standard acceptance driver (`tools/lmx_dev/acceptance_by_tool_wsl.sh`, a WSL script) was not run here, so exit 16 is not verified.
- `14`: the translator refuses with exit 11 (`refused:11`), as expected; the number is read from the case's translator output.

Not checked here: the native exit 16 of `07`–`12`.
