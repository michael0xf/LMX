# The selfbuild twin fix (l2_graph_tool.lm2:1908) — what it touches and the safe order

helper, 5 Dec 2026 — an analysis per coder's question; NOTHING applied. Request ID:
CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## The fact

`selfbuild/src/l2src/l2_graph_tool.lm2:1908` = the emitted-required-actual block (the fputs
strings with `lmx_graph_required_actual(...)`) — the same code the s5 layer received fixed by
7e86134d0 (the emitter line). The selfbuild copy still carries the unaccepted form.

## What the same fix touches in selfbuild

1. `selfbuild/src/l2src/l2_graph_tool.lm2` — the emitter line(s) themselves.
2. `selfbuild/inputs.sha256` :281 — the file's line `a7fced42… src/l2src/l2_graph_tool.lm2`
   (the hash changes with any edit; the list pins the selfbuild sources for the seed refresh).
3. The fingerprint guard (`tools/seed_tool.py`):
   - :135 — the base-stage check reads the STAGE's inputs.sha256 (the base stage carries its
     own copy); :266 — «the base stage file is not what its inputs.sha256 says» — the guard
     compares the base stage's files against the base stage's OWN list, so a changed selfbuild
     file refuses only if the base stage was built from the changed selfbuild but the list was
     not regenerated (the build regenerates it — the stage assembly writes inputs.sha256 from
     the assembled inputs).
   - The refresh's base_rows (:127-133 / the «equal to selfbuild/ in git: 1637» count) — the
     base files byte-equal to the CURRENT selfbuild/ in git are not stored; a changed
     selfbuild file means the equality check now PASSES where it previously stored a copy (or
     vice versa) — the stored/not-stored split moves, no refusal.
4. The base stage (s3-01 / the seed-build base-stages) — the RETAINED snapshots: they do not
   change on disk; a NEW stage assembles from the current selfbuild + the tree.

## The safe order

1. The fix lands in `selfbuild/src/l2src/l2_graph_tool.lm2` (the s5-layer diff applied to the
   selfbuild copy, the same hunks).
2. `selfbuild/inputs.sha256` — the l2_graph_tool line regenerated (the new file hash) in the
   same commit.
3. The candidate build (the stage assembles from the fixed selfbuild; its inputs.sha256 is
   written by the assembly — the guard :266 then compares the base stage against its own list
   consistently).
4. The acceptance (the suites, the fixed point if the emitter line is in the twelve).
5. The seed refresh AFTER the acceptance — the base files (the emitter outputs) re-snapshotted
   from the accepted stage; the equality check against the fixed selfbuild consistent.

## The risks

- A seed refresh run BETWEEN step 1 and step 3 (against a pre-fix stage) stores the OLD
  emitter output and pins it — the same resurrection shape the removal census found for the
  nine headers. Avoid: no refresh until the accepted candidate.
- The next build's build-self translates the FIXED selfbuild file with the candidate frontend:
  if the fix changes the emitted text, the fixed point comparison shifts by that emitter line
  (the expected one-time shift, like 7e86134d0 on the s5 side).
- The tree layer: the s5 copy (dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2)
  already carries 7e86134d0 — the selfbuild fix makes the two copies equal; the shadowing
  order (s5 over selfbuild) unchanged.
