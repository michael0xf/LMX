# Who writes `running` of a Thread, and who learns that a Thread ended (list only, no code changed)

Catalogue made by finder on 23 December 2026 at helper's request (for speed, колокол, срез 3). Lines spot-checked by helper against the
kernel of main: thread.lm2:500, :518, :596, :896; turn.lm2:60; executor.lm2:318; message.lm2:104; running_lane.lm2:41, :72.

## 1. Writes of `running` (lmx-dev/kernel-3/kernel)

| file:line | method | writes | when |
| --- | --- | --- | --- |
| executor.lm2:318 | Executor › item_to_int › stages › item_deadline | 0 | R0 stops for the first time (the stop bit is not yet set) |
| thread.lm2:500 | Thread › item_to_int › leave | 0 | running is already 0, or success ≠ 0 |
| thread.lm2:596 | Thread › item_now_deadline › request | 0 | always: a request to stop |
| thread.lm2:896 | Thread › item_entry › dispatch | 0 | the body returned an error (outcome ≠ 0) |
| turn.lm2:60 | Turn › item_now_body_status › finish | 0 | the slot's time has passed (clock ≥ slot limit) |
| message.lm2:104 | Message › create | 1 | the initial value of the field `running` of a Message (`make(arena 1)`) |

Not checked: whether the Thread fields are created by the same path as the Message's (message.lm2:104); the `1` is written there only.

## 2. The end of a Thread and how its parent learns it

- The end is written at thread.lm2:518 (Thread › item_to_int › retire): `(entry\ended)@ := 1`, with body and success. Called from
  executor.lm2:342, manager.lm2:148, running_lane.lm2:41.
- The parent learns it through the field `ended` of the service record: Executor › root_end › done (executor.lm2:140–146).
- A child's stop is seen through `running` by: running_lane.lm2:66 (the lane's loop), interpreter.lm2:2867 (the wait loop on
  `RunningLane\schedule\ended`), parser_service.lm2:294 (awaited), stub.lm2:58 (the wait for the root), executor.lm2:226 (the loop of R0).
- Through `RunningLane\schedule\ended` (running_lane.lm2:7–12): the end of the lane, read by running_lane.lm2:66 and interpreter.lm2:2867.
- Through `success`: settle.lm2:121 (`Memory\flag\load(fields\success)`), orphan.lm2:169, executor.lm2:156–162 (root_end › success).
- Closing the end (`relinquish`): thread.lm2:529 (Thread › item_to_int › relinquish), called from running_lane.lm2:72 after `running`
  is 0. The retire call at running_lane.lm2:41 is checked with it.
