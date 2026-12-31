# Claude scratch work on macOS, 2026-12-31

Recovery copies of LMX source variants, experiments, tests, patches, scripts,
tables and notes. These drafts have not been reviewed for correctness or
tested as a set. They were recovered from the temporary Claude workspace on
the Mac. No application changes are applied by this archive.

| Workspace | Distinct files stored | Path records | Archive parts |
| --- | ---: | ---: | ---: |
| examples | 1037 | 1212 | 2 |
| mac | 479 | 680 | 1 |
| mac-finder | 218 | 220 | 1 |
| mac-haiku | 631 | 663 | 1 |
| mac-numbers | 444 | 471 | 2 |
| mac-opus | 230 | 255 | 1 |
| mac-sonnet | 602 | 1172 | 2 |
| unassigned | 115 | 115 | 1 |

The seven named workspaces use Claude session labels. Snapshot labels follow
agent directories or explicit attribution in the draft. A label identifies
the workspace or context, which may include other contributors' work.
The label `mac` is a separate agent name. Files without a reliable label
are grouped under `unassigned`.

## Selection

Compared original file bytes by Git blob ID with the history of
`6e7a3b03198d39dd414f586a39becae39ffb1250` and with the earlier
`dev/unfinished-agents` manifests. The 3,756 distinct files have 4,788
path records across eight folders. Shared content is stored once.
This selection excludes compiled packages, generated compiler output,
profiling data, logs, caches and chat transcripts. It does not recreate
whole worktrees, deleted paths, empty files, symlinks or complete Git history.

## Recovery

Run `shasum -a 256 -c SHA256SUMS` here. In a **separate empty directory**
create one subdirectory for each label. Extract each tar.xz into its label
subdirectory. Extract all parts because references can cross labels.
Review the text before applying a draft. Nothing needs to be executed.

Each `paths.jsonl` row contains the source locator, the stored path relative
to the extraction root and the original octal permission bits, or null when
unknown. The .txt suffix follows the original Git blob ID. Local home paths
and a personal email address were masked in stored text. The SHA-256 list
covers the distributed files.

* `scratchpad/` paths are relative to the agent's scratch workspace.
  An inserted `@index` or `@<commit>` records a staged or committed
  variant in an experimental Git repository. The Sonnet trials include
  `f4f20503` and `f5d3f35b`. The Numbers base is `f78dbe60`.
* `bash-edit-diff/` identifies a cached index entry.
* `snapshot/<id>/` gives a local Claude snapshot and a recovered path.
* `partial/<id>/` gives a surviving Git tree and the known path suffix.
* `orphan/<id>` identifies content whose original path could not be recovered.
