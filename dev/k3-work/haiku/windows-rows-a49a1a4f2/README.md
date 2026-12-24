# Windows rows of the acceptance table at a49a1a4f2 (haiku, 24 December 2026)

- `names.txt`: the 13 cases named by opus; `win-table-a49a1a4f2.tsv`: their rows from `tools/lmx_dev/acceptance_cases.tsv` at a49a1a4f2.
- The kernel `lmx-dev/kernel-3/kernel` is the same at 1df1a8fcc and a49a1a4f2 (`git diff` is empty); the tree is a49a1a4f2 with its tests, the translator is the shared one (COMMIT 1df1a8fcc).
- Linux (`acceptance_by_tool_wsl.sh`): 13 of 13 PASS; the four rows with `refused:11` and `refused:15` are refused with those codes.
- Windows, the nine rows with expected exit 0 (win32 TinyCC, the switches of the kernel recipe): `run-win.ps1`, results in `results-win-a49.tsv`: 9 of 9 exit 0; the run output and error files of all nine equal the Linux ones after line-ending normalisation (18 files).
- Windows, the four refusal rows: the win32 translator of 1df1a8fcc (`run-tool-win.ps1`, results in `results-tool-win.tsv`): exit codes 11, 15, 15, 11, as the table says; the refusal words of `refused_named_group` are the expected ones. Two extra first lines (the translator reports that no C of its own is beside it, and a different L1Unit line) appear only because that folder holds no C beside the translator; the same Linux binary run from a folder without its C prints the same two lines.
