# FxSeqSlicePublic: patch for mac-opus (not applied)

- `FxSeqSlicePublic-full.patch`: the complete change, 16 files (the package and `docs/spec/ARCHIVE_MANIFEST.json`), 274 insertions, 147 deletions; sha256 `75af5ba8bc6818423a791658b93fda8790394d9e9a2cf6b8578353228be4838f`. `git apply --check` against HEAD passes; nothing is applied on main.
- `FxSeqSlicePublic-full.stat.txt`: the statistic of the same patch.
- `effect_formatting_review.json`: its source count (53) was already stale at the commit that wrote it (3ac52c293, where the writer's rule gives 55 files); the file keeps no list of names, so the two extra files cannot be named from it, and the count became 55 when the writer re-established the baseline after the contract change (`tools/sync_effects.py:409`).
