# Doubled names in the Commander (for 231; haiku, 28 December 2026)

A name that a module declares at its own level and also gets from an `import:` of another module is refused by 231
(LMX_semantics 5.4.1, 7.1). 230 took the module's own one. The fix writes the bare first step of the own name by its module:
`State\mode` becomes `NcGpsUi\State\mode`, `session\busy()` becomes `NcGpsUi\session\busy()`.

## The files

- `apply.py ROOT [--check]`: finds the doubled names itself (own names of a module, child groups at four spaces under the header
  `Module:`, and the own names of each module named by `import: @Other`), and writes the change in place. Changes only a name that
  is the first step of a path (followed by `\`) or a call (followed by `(`), outside strings and comments, not after `\`, `.`
  or `(i)`, and not where a block nested in the module declares a local or a group of that name. Idempotent: a second run changes
  nothing. `--check` only reports. Modules that head two files (alternatives of the build) are each fixed on their own file.
- `check_lines.py BEFORE_NATIVE AFTER_NATIVE`: checks the change line by line, independently of apply.py: the same files and line
  counts; removing `Module\` from each changed line gives the original line; no inserted prefix stands inside a string or after `#`.
- `method_compare.py BEFORE_C AFTER_C`: compares two translations block by block (a block starts at a line `/*@ KIND NAME`).

## The count (commit 214283dcb; the head of main at the run)

apply.py changes 7 files, 726 lines (a line counts when it differs from the same line of the original; `check_lines.py` reports the same):

| file | module | changed lines |
| --- | --- | --- |
| audio_plot.lm2 | NcAudioPlot | 40 |
| audio_ui.lm2 | NcAudioUi | 167 |
| gps_plot.lm2 | NcGpsPlot | 200 |
| gps_ui.lm2 | NcGpsUi | 101 |
| pdf_ui.lm2 | NcPdfUi | 111 |
| rename_ui.lm2 | NcRenameUi | 104 |
| tables/file.lm2 | NcTableFile | 3 |

The other modules of the list (NcDatabase, NcMachine, NcBatch, NcGpsPlan, NcWindow-related) already carry the full paths of
commander.patch (a24715a10): apply.py finds their doubled names and finds nothing left to write.

`check_lines.py` on the result: 726 changed lines, 0 problems (no insertion inside a string, none after `#`, every change a prefix).

## The proof (in progress)

Speed's `dev/k3-work/speed/release231/commander.sh` was run four times on the two trees of 214283dcb (before, and after = before
with apply.py): 230 on both, 231 on both. The results are reported with the method comparison in the message of the run.
