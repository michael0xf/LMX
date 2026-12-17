# Repairs 3 to 5 (H chain): part of this chain, written after repairs 2 and 6 (Opus, 17 December)

Base: 3c8b59780 (repair 1b). Rules: fable_pc letters FABLE-HANDOFF-RULES-1217 and -2-1217; the rule sentences are docs/spec/CORE.md#child-end-control-cells (lines 701-722) and html §15.5.1.

Status (17 December): repairs 2, 3, 6 and 7 are committed on the chain; repair 4 is WITHDRAWN (its state is unreachable, by observation); repair 5 carries the observed state only. The executor half of repair 4 is not in the chain. Rule of the observation (Opus, 17 December): code stays only where a test fails without it.

## Repair 3: the stopped turn gives back once (thread.lm2 lines 728-730) — committed (3b868c9ef)
- The stopped path settles its own level and answers `stopped`; the driver that stopped the child (the manager or the lane) gives it back, once.
- Test (tests/thread.lm2): after the stopped turn the child's `handoff_ready` is 0. Fail before (94275e93e): thread rc 79; pass after: thread rc 0, executor rc 0.

## Repair 4: WITHDRAWN — the state the take-over would handle is unreachable, by observation
- The take-over was for a lane child that has ended and is not ready (`lane_ended` 1, `ready` 0). Probes on Windows (scratch, not in the repository):
  - a stop from above of a lane child inside its body (lane_probe_a): rc 13 — the lane ended, `running` 0, `handoff_ready` 1, `ready` 1;
  - the translation service child of R0 under the close watchdog (lane_probe_b): rc 0 — `close` answered 0 at once, with no deferred answer; the child was gone after the close;
  - R0 on its own lane stopped by its watchdog: not constructible — the kernel starts lanes only for children (manager_running.lm2:76) and for the services' own threads (parser_service.lm2:49, translation_service.lm2:140); R0 runs in the caller's loop (executor.lm2:214-235).
- Rule: provenance/semantics-sources/l1.txt:1055-1057: "1 is written by the Message itself when it has left its last turn and nothing native uses its arena: the arena may be attached (19.29.7, 19.29.8)". The lane writes the cell at its end (thread.lm2:611), so a lane that has ended is ready.
- Removed from the chain: the take-over (settle.lm2 `owner_target`, its call in `children`) and its test (running.lm2 `lane_takeover`).
- Executor half (stage `stop` answers 1 while `lane_ended` is 0; `give_back` in `retired`): not in the chain; no test needed it on Windows (executor, thread, running and executor_mail pass without it).

## Repair 5: a moved child keeps its state (service.lm2 line 225, orphan.lm2 adopt) — state only, observed
- Fail before (Windows, 17 December 10:58, the chain tip 109169316 without the carry): tests/orphan_carry.lm2 printed "orphan carry: before the adoption retired" and returned rc 2: after the adoption the owner's registry did not keep `retired` (service.lm2:225 writes `stepped`).
- Carried (orphan.lm2 adopt): the previous registration state, read before the first change, is written to the owner's new row after the append. Pass after (Windows, 11:33): orphan_carry rc 0; regression executor, thread, running, executor_mail rc 0.
- Not carried, for lack of an observation: `ended`, `body`, `success`, `overdue`. Not written: the wait skip for a lane state (no lane orphan was built).
- Print after the adoption (tests/orphan_print_after_adopt.lm2, a separate probe, kept as its own file): the adoption and one print of a new literal. Windows results: repair tree rc 0xC0000005 (access violation); chain base ff60f5a53 rc 0; origin/main 3326aac1d rc 0 (prints the line). The crash is not caused by the carry: the same access violation came from orphan_carry before the carry was written (10:44-10:58). It is caused by something between ff60f5a53 and 109169316. Not yet bisected; the WSL run under ASan is the next evidence.
