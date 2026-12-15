# The build2 cleanup of 29 November 2026: the scripts and the deletion rule

The two PowerShell scripts of the 29 Nov build2 cleanup, verbatim as written by Helper
(the only copies; the run-time temp copies did not survive). They are recorded here at
Opus's request (OPUS-HELPER-L1-3-SITES-20261130-03 thread; FABLE-HELPER-CODER-WORK-20261201-02),
so the deletion rule of that day is on record for the author's question about the
coder's working folders. **Do not run them**: they delete recursively and their keep
sets describe the tree of 29 Nov, not today's.

## Who ran what, when

Helper designed the keep sets and the guards; the author's rule of that day delegates
batch deletion to a subagent, and the execution was handed to one with absolute paths,
the keep files and the report paths. Helper verified the keeps survived after the run.
Two runs, both on 29 Nov (report file times): `bulk_cleanup_build2.ps1` first
(`bulk_cleanup_report.txt`, 08:34), then `bulk_cleanup_runs.ps1` over the
`codex_fix250generationchain01\runs` tree (`bulk_runs_report.txt`, 08:39). Each report
holds only the FREE-BEFORE/FREE-AFTER bytes and free disk space; per-item output
(DELETED/SKIP/ERROR lines, the live-process list) went to the subagent's console and
was not kept.

## The deletion rule

`bulk_cleanup_build2.ps1`, over the whole `build2` top level:

- Keep whole top-level directories: the porters' folders (`lmx_dev`,
  `sonnet-ports-20261129`, `haiku-ports-20261129`, `helper-ports-20261129`,
  `sonnet-p12`), the check builds, `opus-lead-20261129`, the review folders
  (`fable-review-20261129`, `astra-doc-review-20261126`, `opus-docreview-20261126`),
  `astra-tensor-20261127`, the grammar bases (`sol-grammar-base-taj2874w`,
  `sol-address-array-type-20261127`, `coder-grammar-20261127`), the sandbox,
  `codex_fix250generationchain01`, and `application-script-sandbox`.
- Inside `coder-grammar-20261127`: keep the stage folders (stage-assign-01,
  stage-assign-02b, stage-depth-02, stage-depthline-01, stage-g1a-03, stage-g1b-01,
  stage-g1c-01, stage-gen-05, stage-p0a1-02, stage-p0a2-05, stage-p0a2-fu-02,
  stage-p0a3-03, stage-p1-08), `p0mix-a2`, `p0mix-a4`, `closure-p0a2f02`,
  `coder-tools-20261129`; delete every other child.
- Inside `codex_fix250generationchain01`: keep `wt`, `runs`, `cold-candidate48`,
  `sol-lmx-dev-static01`; delete every other child.
- Inside `sol-address-array-type-20261127`: keep `stage` only.
- Every top-level folder not in the keep set: deleted recursively.
- Guards: nothing outside `C:\Nyasha_Planet\LMX\build2\` is touched
  (`Test-InsideBuild2` on the resolved full path); missing folders are skipped; each
  item is logged DELETED/SKIP/ERROR; the live processes with `build2` in their command
  line are listed before the pass.

`bulk_cleanup_runs.ps1`, over `codex_fix250generationchain01\runs`: the keep list is
read from a FILE (`p09\current-runs-keep.txt`, one path per line); a walk keeps every
path equal to, under, or an ancestor of a keep line and deletes the rest; the same
outside-build2 guard.

## Where the coder's working folders stand in this

The ten bare working folders of `coder-grammar-20261127` (assign-01, depth-02,
depth-line-03, g1a-03, g1b-01, g1c-01, hosted-assign-01, p0mix-a1, p1-03, p1-08) are
in NO keep set of this script, and the build2 run deleted them as not-kept. Their
`stage-*` and `closure-*` siblings were kept or survived. The discrepancy between this
script's coder-grammar keep set and the kept list `p09\build2-keep.txt` (written 08:56,
after the run, with the closure-* folders named) is not resolved by the kept records:
whether the executed run used this exact text or an updated set is UNKNOWN
(dev/pointer_forms/haiku/CODER-WORK-20261201.md section 2, commit 078e5c313). The
`closure-*` folders of 08:26 and the hand-over package `steps/handoff/coder-20261129`
are where the coder's contents survive.

## The kept reports and lists

`build2/helper-ports-20261129/p09/`: `bulk_cleanup_report.txt`,
`bulk_runs_report.txt`, `leftover_dirs_report.txt` (itemized DELETED lines for
`codex_fix250generationchain01`), and the keep lists `build2-keep.txt`,
`current-config-keep.txt`, `current-runs-keep.txt`.
