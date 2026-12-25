# Methods of the signatures Calls\Body and Calls\Host: address taken, outer bare names (kernel 213, main c6e0558ec)

**Signatures.** Body = group inputs `arena :@KernelArena`, `lexical :@KernelLmx`, `result :@int`, return int (`Calls\body_data`, lmx-dev/kernel-3/kernel/calls.lm2:17). Host = `lexical :@KernelLmx`, return int (`Calls\host_data`, calls.lm2:22). Candidate = its group has exactly these inputs (names and types) and methods returning int. 33 candidate methods in 21 groups.

**Addresses.** `@(Group\method)` or the path `Group\method` used as a value (not followed by `(`), found by text in lmx-dev/kernel-3/{kernel,tests,programs}, lmx-dev/libraries, docs/runtime_server/native, docs/com.mtk.map (no old/, no build/). A site with a class prefix goes to that class only; a site without one goes to the same file, or to all same-named methods when none is in the file.

**Outer names.** Inputs and labels (including `name :type value` lines) of the group immediately above. **Bare reads**: a name in the body, including the head of a path (`postman\turn`). **Bare writes**: `name :=`, `name +=` and other compound assignments, `++`, `--`, `@name`; a write by path (`A\b := …`) is not counted. Methods of the same group called by bare name are scanned too.

| # | address taken (first site; all sites) | method (file:line) | group above | bare reads of outer names (line) | bare writes of outer names (line) | where the written cell is read later (same file, by line) |
|---|---|---|---|---|---|---|
| 1 | lmx-dev/kernel-3/kernel/deliver.lm2:237; all: lmx-dev/kernel-3/kernel/deliver.lm2:237 | lmx-dev/kernel-3/kernel/deliver.lm2:242 `arena_lexical_result\run` (Body) | Deliver | postman (deliver.lm2:253) | - | - |
| 2 | lmx-dev/kernel-3/kernel/interpreter.lm2:8251; all: lmx-dev/kernel-3/kernel/interpreter.lm2:8251, lmx-dev/kernel-3/kernel/tool.lm2:862 | lmx-dev/kernel-3/kernel/interpreter.lm2:8338 `arena_lexical_result\serve` (Body) | Interpreter | - | - | - |
| 3 | lmx-dev/kernel-3/kernel/parser_service.lm2:50; all: lmx-dev/kernel-3/kernel/parser_service.lm2:50 | lmx-dev/kernel-3/kernel/parser_service.lm2:61 `arena_lexical_result\serve` (Body) | ParserService | - | - | - |
| 4 | lmx-dev/kernel-3/kernel/thread.lm2:48; all: lmx-dev/kernel-3/kernel/thread.lm2:48 | lmx-dev/kernel-3/kernel/thread.lm2:60 `arena_lexical_result\letters` (Body) | Thread | - | - | - |
| 5 | lmx-dev/kernel-3/tests/exchange_loop.lm2:12; all: lmx-dev/kernel-3/tests/exchange_loop.lm2:12 | lmx-dev/kernel-3/tests/exchange_loop.lm2:40 `lexical\start` (Host) | ExchangeLoop | - | - | - |
| 6 | lmx-dev/kernel-3/tests/exchange_loop.lm2:21; all: lmx-dev/kernel-3/tests/exchange_loop.lm2:21 | lmx-dev/kernel-3/tests/exchange_loop.lm2:66 `serve_body\run` (Body) | ExchangeLoop | - | - | - |
| 7 | lmx-dev/kernel-3/tests/exchange_loop.lm2:22; all: lmx-dev/kernel-3/tests/exchange_loop.lm2:22 | lmx-dev/kernel-3/tests/exchange_loop.lm2:128 `lend_body\run` (Body) | ExchangeLoop | - | - | - |
| 8 | lmx-dev/kernel-3/tests/executor.lm2:9; all: lmx-dev/kernel-3/tests/executor.lm2:9 | lmx-dev/kernel-3/tests/executor.lm2:11 `lexical\awaited` (Host) | ExecutorCheck | - | - | - |
| 9 | lmx-dev/kernel-3/tests/executor.lm2:10; all: lmx-dev/kernel-3/tests/executor.lm2:10 | lmx-dev/kernel-3/tests/executor.lm2:25 `arena_lexical_result\refusing` (Body) | ExecutorCheck | - | - | - |
| 10 | lmx-dev/kernel-3/tests/executor_mail.lm2:91; all: lmx-dev/kernel-3/tests/executor_mail.lm2:91 | lmx-dev/kernel-3/tests/executor_mail.lm2:7 `arena_lexical_result\run` (Body) | ExecutorMailCheck | - | - | - |
| 11 | lmx-dev/kernel-3/tests/ownership.lm2:325; all: lmx-dev/kernel-3/tests/ownership.lm2:325, lmx-dev/kernel-3/tests/ownership.lm2:597 | lmx-dev/kernel-3/tests/ownership.lm2:17 `arena_lexical_result\run` (Body) | OwnershipCheck | - | - | - |
| 12 | lmx-dev/kernel-3/tests/ownership.lm2:655; all: lmx-dev/kernel-3/tests/ownership.lm2:655 | lmx-dev/kernel-3/tests/ownership.lm2:17 `arena_lexical_result\read` (Body) | OwnershipCheck | - | - | - |
| 13 | lmx-dev/kernel-3/tests/parser_service.lm2:12; all: lmx-dev/kernel-3/tests/parser_service.lm2:12 | lmx-dev/kernel-3/tests/parser_service.lm2:39 `lexical\asking` (Host) | ParserServiceCheck | - | - | - |
| 14 | lmx-dev/kernel-3/tests/running.lm2:292; all: lmx-dev/kernel-3/tests/running.lm2:292 | lmx-dev/kernel-3/tests/running.lm2:21 `arena_lexical_result\child` (Body) | RunningCheck | isolation (running.lm2:35) | isolation (running.lm2:36) | isolation@36 read at lines [5, 35, 43, 58, 69, 84, 90, 299, 310] |
| 15 | lmx-dev/kernel-3/tests/running.lm2:264; all: lmx-dev/kernel-3/tests/running.lm2:264 | lmx-dev/kernel-3/tests/running.lm2:21 `arena_lexical_result\owner_read` (Body) | RunningCheck | isolation (running.lm2:43) | - | - |
| 16 | lmx-dev/kernel-3/tests/running.lm2:292; all: lmx-dev/kernel-3/tests/running.lm2:292 | lmx-dev/kernel-3/tests/running.lm2:21 `arena_lexical_result\parent` (Body) | RunningCheck | isolation (running.lm2:58); isolation (running.lm2:69) | isolation (running.lm2:54) | isolation@54 read at lines [5, 35, 43, 58, 69, 84, 90, 299, 310] |
| 17 | lmx-dev/kernel-3/tests/running.lm2:305; all: lmx-dev/kernel-3/tests/running.lm2:305 | lmx-dev/kernel-3/tests/running.lm2:21 `arena_lexical_result\parent_manages` (Body) | RunningCheck | isolation (running.lm2:84); isolation (running.lm2:90) | isolation (running.lm2:81) | isolation@81 read at lines [5, 35, 43, 58, 69, 84, 90, 299, 310] |
| 18 | lmx-dev/kernel-3/tests/running.lm2:456; all: lmx-dev/kernel-3/tests/running.lm2:456 | lmx-dev/kernel-3/tests/running.lm2:21 `arena_lexical_result\count` (Body) | RunningCheck | - | - | - |
| 19 | lmx-dev/kernel-3/tests/running.lm2:335; all: lmx-dev/kernel-3/tests/running.lm2:335 | lmx-dev/kernel-3/tests/running.lm2:110 `lexical\drain` (Host) | RunningCheck | - | - | - |
| 20 | lmx-dev/kernel-3/tests/running.lm2:335; all: lmx-dev/kernel-3/tests/running.lm2:335 | lmx-dev/kernel-3/tests/running.lm2:110 `lexical\complete` (Host) | RunningCheck | - | - | - |
| 21 | lmx-dev/kernel-3/tests/running.lm2:456; all: lmx-dev/kernel-3/tests/running.lm2:456 | lmx-dev/kernel-3/tests/running.lm2:110 `lexical\keep` (Host) | RunningCheck | - | - | - |
| 22 | lmx-dev/kernel-3/tests/service_text.lm2:20; all: lmx-dev/kernel-3/tests/service_text.lm2:20 | lmx-dev/kernel-3/tests/service_text.lm2:38 `lexical\asking` (Host) | ServiceTextCheck | - | - | - |
| 23 | lmx-dev/kernel-3/tests/thread.lm2:9; all: lmx-dev/kernel-3/tests/thread.lm2:9 | lmx-dev/kernel-3/tests/thread.lm2:11 `lexical\answer` (Host) | ThreadCheck | - | - | - |
| 24 | lmx-dev/kernel-3/tests/thread.lm2:9; all: lmx-dev/kernel-3/tests/thread.lm2:9 | lmx-dev/kernel-3/tests/thread.lm2:11 `lexical\success` (Host) | ThreadCheck | - | - | - |
| 25 | lmx-dev/kernel-3/tests/thread.lm2:10; all: lmx-dev/kernel-3/tests/thread.lm2:10 | lmx-dev/kernel-3/tests/thread.lm2:26 `arena_lexical_result\fail` (Body) | ThreadCheck | - | - | - |
| 26 | lmx-dev/kernel-3/tests/turn_lent.lm2:13; all: lmx-dev/kernel-3/tests/turn_lent.lm2:13 | lmx-dev/kernel-3/tests/turn_lent.lm2:44 `lexical\start` (Host) | TurnLentCheck | - | - | - |
| 27 | lmx-dev/kernel-3/tests/turn_lent.lm2:23; all: lmx-dev/kernel-3/tests/turn_lent.lm2:23 | lmx-dev/kernel-3/tests/turn_lent.lm2:72 `serve_body\run` (Body) | TurnLentCheck | - | - | - |
| 28 | lmx-dev/kernel-3/tests/turn_lent.lm2:24; all: lmx-dev/kernel-3/tests/turn_lent.lm2:24 | lmx-dev/kernel-3/tests/turn_lent.lm2:104 `lend_body\run` (Body) | TurnLentCheck | - | - | - |
| 29 | lmx-dev/kernel-3/tests/turn_lent_ground.lm2:11; all: lmx-dev/kernel-3/tests/turn_lent_ground.lm2:11 | lmx-dev/kernel-3/tests/turn_lent_ground.lm2:42 `lexical\start` (Host) | TurnLentGroundCheck | - | - | - |
| 30 | lmx-dev/kernel-3/tests/turn_lent_ground.lm2:21; all: lmx-dev/kernel-3/tests/turn_lent_ground.lm2:21 | lmx-dev/kernel-3/tests/turn_lent_ground.lm2:70 `serve_body\run` (Body) | TurnLentGroundCheck | - | - | - |
| 31 | lmx-dev/kernel-3/tests/turn_lent_ground.lm2:22; all: lmx-dev/kernel-3/tests/turn_lent_ground.lm2:22 | lmx-dev/kernel-3/tests/turn_lent_ground.lm2:129 `lend_body\run` (Body) | TurnLentGroundCheck | - | - | - |
| 32 | lmx-dev/kernel-3/tests/turn_lent_root.lm2:24; all: lmx-dev/kernel-3/tests/turn_lent_root.lm2:24 | lmx-dev/kernel-3/tests/turn_lent_root.lm2:101 `serve_body\run` (Body) | TurnLentRoot | - | - | - |
| 33 | lmx-dev/libraries/catalogue/small/demo.lm2:18; all: lmx-dev/libraries/catalogue/small/demo.lm2:18 | lmx-dev/libraries/catalogue/small/demo.lm2:22 `host\answer` (Host) | Demo | - | - | - |

**COUNTS.** Methods 33; with an address site 33; methods that read an outer bare name 5; methods that write an outer bare name 3; bare writes 3.

**Caveats.** The scan reads text, not the compiler. "Read later" means a later line of the same file, not a run order. Address sites are matched by group and method name, with the class prefix when given. Names reached through a path of the method's own group, or hidden in a macro-like form, can be missed. Explicit paths to the group above (e.g. `RunningCheck\isolation := 9` at running.lm2:263) are writes by path and are not in the bare count.
