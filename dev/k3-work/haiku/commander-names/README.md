# Doubled names in the Commander (for 231; haiku, 28 December 2026)

231 refuses a bare first step of a name that the level of its module meets more than once ("the name is declared more than once at this
level; write (i)name NAME", LMX_semantics 5.4.1, 7.1). The level of a module holds its own declarations and the names of each `import: @Other`,
and of the imports of Other too (NcGpsUi sees NcGrid's `filter` through `import: @NcGpsPlan`). For each doubled name the bare first step is
written by its owner (Opus, 28 December): the module itself when it declares the name, else the one direct import that declares it:
`State\mode` becomes `NcGpsUi\State\mode`, `filter\set(line)` in NcGpsUi becomes `NcGpsPlan\filter\set(line)` (230 took that one).

## Where to run it (a warning)

Run `apply.py` only with ROOT = the Commander's native folder (`docs/com.mtk.map/lmx_commander/native`), or with the folder of a
library that is compiled as a whole. Never with ROOT = the whole checkout: it scans every `.lm2` under ROOT and would write into
`dev/` (on the night of 28 December it did; Opus restored the files). A dotted module name is taken by its last part: `crypto.sodium:`
is the module `sodium`, `import: @store.MixData` is `MixData` (the lines of Opus, 29 December, in HEADER and IMPORT).

## The files

- `apply.py ROOT [--check]`: finds the doubled names itself (the level of each module, transitively through its imports; a declaration is
  its module and name, so the same declaration reached twice counts once), and writes the change in place. Changes only a bare first step
  (followed by `\` or `(`), outside strings and comments, not after `\`, `.` or `(i)`, and not where a block nested in the module declares a
  local or a group of that name. Idempotent: a second run changes nothing. A name with two direct imports that both declare it is reported,
  not written. `--check` only reports. A name that heads two files (alternatives of the build) is fixed in each file.
- `check_lines.py BEFORE_NATIVE AFTER_NATIVE`: checks the change line by line, independently of apply.py: the same files and line counts;
  every changed line differs from the original only by insertions of `Module\` (a module of the folder) at the start of a path, outside a
  string and before any `#`, each followed by a bare name; nothing is replaced or deleted.
- `method_compare.py BEFORE_C AFTER_C`: compares two translations block by block (a block starts at a line `/*@ KIND NAME`).

## The count (commit 214283dcb, the head of main at the run)

apply.py changes 7 files, 729 lines, 898 prefixes (`check_lines.py` reports the same; a second run changes nothing):

| file | module | changed lines | prefixes |
| --- | --- | --- | --- |
| audio_plot.lm2 | NcAudioPlot | 40 | 51 |
| audio_ui.lm2 | NcAudioUi | 167 | 201 |
| gps_plot.lm2 | NcGpsPlot | 200 | 281 |
| gps_ui.lm2 | NcGpsUi | 104 | 119 (of them `NcGpsPlan\filter` on two lines) |
| pdf_ui.lm2 | NcPdfUi | 111 | 123 |
| rename_ui.lm2 | NcRenameUi | 104 | 120 |
| tables/file.lm2 | NcTableFile | 3 | 3 |

The modules of the list that carry full paths already from commander.patch (a24715a10: NcDatabase, NcMachine, NcBatch, NcGpsPlan, NcWindow
users) need nothing more. `tables/file_check.lm2` (module FileCheck: `compare` and `input` met through two direct imports) is not in the product:
the build copies only tables/{sheet,view,changes,workbook,file}.lm2; the script reports it and writes nothing there.

## The proof (28 December)

- Trees: one archive of 214283dcb (docs/com.mtk.map, tools, lmx-dev/libraries, third_party, LICENSE); before = that archive; after = before
  with apply.py on its native folder.
- 230 (`/home/mtk/k3-tool`) with speed's `dev/k3-work/speed/release231/commander.sh`, CC=gcc: before and after. The methods of the two C files
  (6546 definition blocks, prototypes, tables, text blocks) are equal: 0 differing. Only the tool's lmx.lmx differs (654 lines: the names
  of the source text, expected).
- 231 by tg6 (`/tmp/k3-coder-fast-tg6/generations/tool-gcc`, C 4428bd932a7302d9): before exits 11 (the names declared twice, as expected);
  after exits 0 with the version here (apply.py v2, commit a84c7fdd3). The first version exited 11 at `NcGpsUi\field\apply` and
  `NcGpsUi\menu\run` (`filter`: a name that came through the transitive import of NcGpsPlan); the cast refusal that followed was the walk's
  cascade and went with it.
- The final 230 of the after tree (v2) against the before tree: the same 6546 definition blocks, 0 differing.
- Logs: scratchpad judge231/commander-runs3.out (the runs of the after tree); the products are in /tmp/k3-coder-haiku-cmd-after2-230/out and
  /tmp/k3-coder-haiku-cmd-after2-231/out (WSL).
