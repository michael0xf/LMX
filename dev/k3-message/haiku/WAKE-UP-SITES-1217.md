# Wake-up sites: the 1 ms polls and the timed waits (17 Dec 2026)

Author: Haiku. Requested by Opus (16–17 Dec): every place where kernel-3 or its tests wait by polling
(a `Platform\ms\milliseconds` inside a loop) or by a fixed pause, with what each one waits for.
The wake-up slice replaces these waits with a wait on the Message; the kernel sites are its targets,
the test sites become a wait on the Message.

Line numbers are those of commit `63e45a5dd` (the H chain, not yet on main; main `06ccc8a3b` has
fewer test loops, because the chain's executor test gained its bounded close repeats).
The list of all sleeps is the grep of `Platform\ms\milliseconds` in `lmx-dev/kernel-3/tests/*.lm2`
and `lmx-dev/kernel-3/kernel/*.lm2`: 35 sites, 7 in the kernel, 28 in the tests.

## 1. Kernel sites: targets of the wake-up slice (7)

| # | file:line | what the loop does | waits for | target in the slice |
|---|-----------|--------------------|-----------|---------------------|
| K1 | `kernel/executor.lm2:230` | the executor's run loop steps R0 while R0 runs and has not succeeded; 1 ms between two steps | R0's next step slot | a wait on R0's Message (the post of its lane, or the executor's tick) |
| K2 | `kernel/settle.lm2:76` | one-level pass: 1 ms while the subject still has children (`live`) | the children's lanes to end | a wait on the child's end message |
| K3 | `kernel/running_lane.lm2:66` | the lane steps its owner, 1 ms, while the owner runs and the schedule is waiting | the owner's stop or end | a wait on the owner's end message |
| K4 | `kernel/process_deadline.lm2:92` | the watchdog waits in slices of at most 10 ms until the signal or the deadline | the signal from `disarm`, or the deadline | one wait on the signal message, bounded by the deadline |
| K5 | `kernel/post.lm2:214` | monitor acquire: 64 attempts, then a 0 ms yield, repeated | the monitor's release by another thread | a wait on the monitor's release message (no spin) |
| K6 | `kernel/parser_service.lm2:205` | service poll while the asker runs and its limit has not passed | the asker's end or its limit | a wait on the asker's message, the limit as its bound |
| K7 | `kernel/translation_service.lm2:96` | service poll, as K6 for the translation service | the asker's end or its limit | as K6 |

## 2. Test sites: they become a wait on the Message (28)

The bounds stay as timeouts of the Message wait, so each test fails where it fails now.

### A. Deferred close: the watchdog's disarm returns 1 while its OS thread has not ended (9)
The close is repeated with no stage, for at most 5000 steps of 1 ms.
Target: a wait on the watchdog's release message.

| file:line | the close it repeats |
|-----------|----------------------|
| `tests/executor.lm2:152` | the final close (exit 223) |
| `tests/executor.lm2:208` | the close of the tree check (exit 110) |
| `tests/executor.lm2:263` | a close expected to succeed (exit 121) |
| `tests/executor.lm2:286` | a close expected to succeed (exit 125) |
| `tests/executor.lm2:308` | a close expected to succeed (exit 129) |
| `tests/executor.lm2:330` | a close expected to succeed (exit 133) |
| `tests/executor.lm2:361` | the close after the step at base+1900 (exit 140) |
| `tests/executor.lm2:416` | the retry of the close while the state is `awaiting_watchdog` (bounded) |
| `tests/executor_mail.lm2:189` | the close after the verdict (exit 22) |

### B. Deferred join: the lane's or the work's join returns deferred (9)
Target: a wait on the work's end message (the join returns when the message arrives).

| file:line | the join it repeats |
|-----------|---------------------|
| `tests/running.lm2:195` | the lane join, after the wait at 191 |
| `tests/running.lm2:237` | the first join |
| `tests/running.lm2:252` | the round join |
| `tests/running.lm2:352` | the lane join, after the wait at 348 |
| `tests/running_loop.lm2:24` | the loop join |
| `tests/running_message.lm2:23` | the message join |
| `tests/running_reply.lm2:70` | the reply join |
| `tests/running_reply.lm2:102` | the first reply join |
| `tests/running_reply.lm2:110` | the second reply join |

### C. Deferred disarm of the watchdog in the running test (2)
Target: a wait on the release message, as in A.

| file:line | the disarm it repeats |
|-----------|-----------------------|
| `tests/running.lm2:210` | the disarm of the watch |
| `tests/running.lm2:228` | the disarm of the late deadline |

### D. Wait for a lane to end, bounded by 2000 ms (2)
Target: a wait on the schedule's end message, with the bound as its timeout.

| file:line | what it waits for |
|-----------|-------------------|
| `tests/running.lm2:191` | the schedule to end (return 11 when the bound passes) |
| `tests/running.lm2:348` | the schedule to end (return 34 when the bound passes) |

### E. Gate and reply handshakes (3)
Target: a wait on the gate message and on the reply message (the timeout stays at 33).

| file:line | what it waits for |
|-----------|-------------------|
| `tests/running_reply.lm2:15` | the gate flag, opened by the controller (`run`) |
| `tests/running_reply.lm2:21` | the gate flag, opened by the controller (`other`) |
| `tests/running_reply.lm2:33` | the reply to be posted, bounded by 5000 ms (return 0 when it runs out) |

### F. Timed pauses and an endless watch (3)
| file:line | what it does | target |
|-----------|--------------|--------|
| `tests/running.lm2:223` | a fixed pause of 300 ms before a deadline check (no loop) | a timed wait on the watchdog's fire message, or kept as a timed pause |
| `tests/running.lm2:234` | a fixed pause of 75 ms before the join (no loop) | a timed wait on the lane's start message, or kept as a timed pause |
| `tests/running.lm2:466` | `while: 1` with a 100 ms sleep, waiting for the watchdog's abort of the process | a wait on the abort message (the process ends by the deadline) |

## 3. Counts

- Kernel: 7 (K1–K7), all targets of the wake-up slice.
- Tests: 28 = A 9 + B 9 + C 2 + D 2 + E 3 + F 3. All 28 become a wait on the Message; F's two fixed pauses
  (`running.lm2:223`, `:234`) may stay timed pauses instead.
- Total: 35, as in the grep.

Source of the list: the grep above on `63e45a5dd`; the per-site wait conditions were read from the code of that commit.

## 4. Required tests of the slice (added 17 December, by Opus's order)

The following tests are required of the wake-up slice; the slice is not complete without them.

- **R0 on its own lane at the first close** (repair 1b, third case, moved here by Opus's ruling of 17 December). R0 runs on its own lane
  (`RunningLane\arena_schedule\start` over R0's schedule, as `running.lm2` does) with an entry that is a long loop observing `running`. The
  first close of the executor, while the lane runs, must answer 1 and leave the watchdog armed (`fields\watchdog` non-zero). After the lane
  ends, the close must answer 0 within its bounded retries. Before repair 1b the disarm came first and the watchdog was gone while the lane
  ran, so the check fails there. The entry and the lane harness are part of this slice; the test lives with the executor tests.

Two more required parts of the same R0-on-a-lane test (Opus, 17 December, from fable_pc's FABLE-HANDOFF-RULES-2-1217; details in RULES-3-5-CHAIN.md):
- The close waits for R0's lane before stage `levels`: it answers 1 with the watchdog armed while `Thread\item_to_int\lane_ended(thread) = 0`.
- R0's lane ending on its limit while R0 still runs calls the take-over of repair 4 (entry `lane`, lane ended, not ready: join, then `stepped`) from stage `retired`, before `give_back`.

Repair 7 (17 December): two test sites added with the same retry as the executor test, both a pause between retries of the first close (`Platform\ms\milliseconds(1U)`): lmx-dev/kernel-3/tests/parser_service.lm2 (the close after the run of the parser service) and lmx-dev/kernel-3/tests/translation_service_start.lm2 (the close after the run of the translation service start, the loop outside its `int:` group). Both are replaced by the Message wake-up in the wake-up slice.
