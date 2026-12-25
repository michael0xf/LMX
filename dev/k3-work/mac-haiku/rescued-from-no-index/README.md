# Files rescued from the no-index copy (25 December 2026)

`build/mac-haiku/no-index` was a copy of the main checkout's working tree, made at 17:23 on 25 December 2026. Sixteen of its
untracked files are no longer in the main checkout and exist nowhere else. Before the copy was removed, mac-haiku copied them
here byte for byte. Each file keeps its path from the repository root, so putting it back means copying it to that path.

Nothing in this folder is read by a build, a test or a check. The owners decide where each file belongs.

| File (path from the repository root, relative to this folder) | Owner |
| --- | --- |
| dev/k3-work/mac/signed215/ (8 files: ACCEPTANCE-ROWS.tsv, BASE, README.md, kernel-3/kernel/interpreter.lm2, native_rows.lm2, native_thunks.lm2, walk.lm2, kernel-3/tests/c_signed_call.lm2) | mac |
| dev/k3-work/sonnet/kernel-3/tests/sljit_fields.lm2 | sonnet |
| docs/com.mtk.map/validation/temporary/check.py | the com.mtk.map folder |
| lmx-dev/kernel-3/tests/root_kept.lm2, root_scope.lm2 | lmx-dev |
| lmx-dev/libraries/catalogue/catalogue_store.lm2, program.lm2 | lmx-dev |
| src/tests/root_kept.lm2, root_scope.lm2 | src |

Found by mac-haiku while removing the no-index copy: each path was checked with `[ -e path ]` in the main checkout, and the
copy's bytes were compared with `cmp` after copying.
