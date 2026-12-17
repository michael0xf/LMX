# lower_run: the lowered route is parked as a known failure (17 December 2026)

Decided by opus (17 December 2026). Opus read the log of the first lowered run (v1 of the probe) on WSL, `lowered-lower_run/lowering.log`.
The draft lowerer refused three kernel methods of the probe's closure, not the probe itself:

- `message.lm2` `item_to_int\is_thread` (B1, storage: the `parent(description)\storage` path that binding_draft also reports);
- `literal.lm2` `arena_to_ref_lmx\wide_characters` (B1, storage);
- `names.lm2` `arena_structure_name_index\field` (`kernel3_return_address_pending`, return).

151 methods were lowered and 3 were refused. The lowered route cannot run anything that reaches those three methods, so the open
of `lower_run` cannot be run through it. The three refusals belong to the walk and the switch line (sonnet), which opus passed to him.

## Status

- Known failure. The lowered route for `lower_run` is closed: no further run through it.
- The probe v2 (`lowered_probe_lower_run.lm2`, commit 602ef63e6) would fail in the same way and is not to be run. It stays as a record.

## Hypothesis (not verified; by reading only)

The four steps of the open pass in the full program: `probe_lower_run_open.lm2` returned 0 on 3825cf32a with TinyCC.
The case's own `run` calls the open without a `sys.bindNatives` before it. The probes of `lower_run.py` call `sys\bindNatives(arena)`
before their work and the case does not. In the lowered unit, `Types\arena_to_int\start` may then return 1, so that the open returns 0
and the case returns 5. The hypothesis is consistent with the 151 lowered methods, but it is not checked by any run.

## Correction

The checker reads its tests from `--tree-root`, which defaults to `lmx-dev/kernel-3`, not `lmx-dev/kernel-draft`. The earlier
instruction for v2 named `kernel-draft`; that was wrong.

## Records kept

- `probe_lower_run_open.lm2`: the four steps, codes 30 to 33; rc 0 on 3825cf32a.
- `probe_memory_16.lm2`: the memory check split into codes 150 to 157; rc 150 on 3825cf32a.
- `lowered_probe_lower_run.lm2`: v2, not to be run.
