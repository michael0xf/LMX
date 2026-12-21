# Arena candidate: native comparison, 21 December 2026

BEFORE: `git archive f20f1280eabf1b8e1464acd68474194c9a53e4e6 lmx-dev tests tools`; AFTER: the same BASE with the coder overlay including arena candidate `42c8bff32`. Python bootstrap generated each side; pinned TinyCC compiled the outputs; both ran from the same complete BEFORE root with the same module list. `callback` uses the corrected `CallbackCheck\check\run`.

All 26 pairs have identical exit codes and stdout bytes: 24 exit 0, and two have equal nonzero exits. The latter are parity, not passing tests. No pair differed or was unavailable. The first attempt used an incomplete BEFORE root and is excluded. TinyCC emitted the same pointer/integer-size warning on both sides of `physical`; all other compile stderr was empty. Full per-side input-C and stdout hashes, times and nonzero excerpts are in `terra-natives-20261221.json`. Paths under /tmp in that receipt are transient.

| Case | Result | Exit |
| --- | --- | ---: |
| reader_check | EQUAL_ZERO | 0 |
| kernel_lines | EQUAL_ZERO | 0 |
| static_rules | EQUAL_ZERO | 0 |
| fold | EQUAL_ZERO | 0 |
| printer | EQUAL_ZERO | 0 |
| physical | EQUAL_ZERO | 0 |
| arrays | EQUAL_ZERO | 0 |
| l1_unit | EQUAL_ZERO | 0 |
| walk_check | EQUAL_NONZERO | 5 |
| l1_emit_expr | EQUAL_ZERO | 0 |
| l1_receivers | EQUAL_ZERO | 0 |
| l1_two_routes | EQUAL_ZERO | 0 |
| l1_emit_decl | EQUAL_ZERO | 0 |
| l1_emit_stmt | EQUAL_ZERO | 0 |
| forms | EQUAL_ZERO | 0 |
| builder_pair | EQUAL_ZERO | 0 |
| l1_emit_fn | EQUAL_ZERO | 0 |
| definition_collision_check | EQUAL_ZERO | 0 |
| thread | EQUAL_ZERO | 0 |
| mail | EQUAL_ZERO | 0 |
| callback | EQUAL_ZERO | 0 |
| running | EQUAL_ZERO | 0 |
| extents | EQUAL_NONZERO | 3 |
| p0_square_terminal | EQUAL_ZERO | 0 |
| conversion | EQUAL_ZERO | 0 |
| memory | EQUAL_ZERO | 0 |

`walk_check` exit 5: the own reference reported two differences on both sides. `extents` exit 3: the same one red extent case was reported on both sides.

The after-only `TerraArenaPageIndexCheck` translated and ran with exit 0. OOM fallback and 32-bit remain untested.
