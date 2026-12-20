# What holds the memory of a catalogue build (coder, 19 December 2026)

Opus asked for three lines after the real check of the slots (commit fe259a534) showed a catalogue build of `lmx-dev/kernel-3`
at 1160 MiB in the syntax phase, 158 s. His word: later, not now; the Python bootstrap goes away.

1. **What holds it.** `export_graph` (`lmx-dev/bootstrap/catalogue.py:85`) builds the export of ALL files in memory at once.
   In the syntax phase every parse tree is kept (`graph_worker.build`: `trees[name]` for the 212 files of the kernel) and
   then the rows of every file; `publish_json` writes the finished structure only at the end: 135 MB of JSON made from about
   1 GB of Python objects. In static and translate the same, plus the captured graph of every compiled method
   (`capture_graph=True`).

2. **Whether the rows can be written per file.** In the syntax phase yes, and it bounds the memory: the rows of a file depend
   on that file's tree alone, so each file's rows can be written as soon as its tree is read and both dropped; what remains
   is one file over the Python baseline, under 300 MiB by estimate (not measured). In static and translate the analysis is
   one whole program and must stay whole: the 650 MiB baseline of a translation stays; the rows could still be written per
   file after the analysis, which takes that phase from about 1400 MiB to near the baseline.

3. **What it costs.** A change in the temporary bootstrap (`catalogue.py`, the graph worker) and in the form its reader
   accepts: `tools/lmx_dev/catalogue_export.py` (`open_export`) streams on read already and would take the rows file by
   file in the same JSON shape; its tests are `tests/test_catalogue_export_streaming.py` and
   `tests/test_catalogue_phase_retention.py`.

The same cause explained a translation: with the catalogue export a translation of the kernel closure took 1384 and 1408 MiB
and 344 s; without it 649 and 621 MiB and 192 s (commit fe259a534: a translation writes no catalogue by default).
