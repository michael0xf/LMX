Superseded: CORE §7 (1e7c75f80) supersedes these notes; kept here as history only.

# Waits and cross-thread access in the translation service and the packet path

Status: report only. No kernel code is changed by this note. Basis: origin/main 47ee25875; the cited kernel-3 files are unchanged since 1ad97dce6. Line numbers are of that tree.

## 1. The rule this inventory applies

Author, relayed by opus, 16 December 2026 (verbatim):

- «никаких локов кроме как в почте нигде в ядре нет»
- «Не используйте Си-многопоточность, то есть сразу пишите в Message которая надстройка над выбранными Си реализациями»
- «совместное чтение из массивов есть, а записи нет, больше никаких изъянов у Message нет»
- «Даже если кажется что это замедляет -- надо разбираться почему»
- «Все накладные расходы почты легко окупаются тем что вся уместная асинхронность касается довольно громоздких структур которые сами по себе акторы»

Consequences used below:

- Shared reads of arrays and records are allowed; shared writes are not.
- Every wait becomes a mail operation, not a poll or a clock check.
- The running check of the current Thread, read at loop back edges (CORE section 7, "The running check"), is part of the Message record and stays. Note: this note could not find the text of CORE section 7 in this repository (git grep of origin/main finds no match), so the rule is taken from opus's relay.

## 2. Which mail operation expresses each kind of wait

| What the code waits for | Mail operation that expresses it | Exists today |
|---|---|---|
| a reply to a request (matched by its number) | the sender's wait state (15.11.1); the work after the reply moves into the answer call or the outcome handler, in a later turn | `select_owned` is non-blocking by design (opus, 16 December: the turn never suspends at an ask) | correct; the loop is restructured |
| the end of a child | an end letter from the child to its parent, received in the parent's box | no end-letter convention; joins are C `pthread_join` |
| a stop (budget spent) | the stop is the running check of the current Thread (stays); a stop for a child is a letter the child receives at its own running check | the running check exists; the stop letter does not |
| the start of a child | a start letter, or the scheduler's own step of the child (no C thread) | no |

## 3. Inventory

Columns: id, site (file:line), what it reads or waits, what it waits for, mail operation, status. Status: STAYS (part of the Message record), REPLACE (poll, clock wait, C thread or join), READ (shared read of a record, allowed), WRITE (shared write, must become a send), REVIEW (decision for opus).

### 3.1 Reply waits (polls)

| id | site | what it reads or waits | waits for | mail operation | status |
|---|---|---|---|---|---|
| P1 | translation_service.lm2:83-97 (`awaited`, `while: 1`) | polls `select_owned` (85) and sleeps 1 ms (96, `Platform\ms\milliseconds(1U)`) | a reply numbered `number` | post with an answer destination, then end the turn | REPLACE |
| P2 | translation_service.lm2:94 `Thread\item_to_int\running(asker)` | asker is the current thread (asserted at line 74) | the stop of the current thread | running check of the current Thread (CORE 7) | STAYS |
| P3 | translation_service.lm2:82, 94 `Clock\ulong\now()`, `Clock\stamp_now\read(...) >= (schedule\limit)@` | wall clock against the budget | a stop (budget spent) | the stop arrives through the running check (P2), set by the scheduler's tick (thread.lm2:679, 702); the awaited loop must not read the clock | REPLACE |
| P4 | parser_service.lm2:193-205 (`awaited`, `while: reply = 0`) | polls the box and sleeps 1 ms (205) | the parser's reply numbered `number` (comment 183-184: a late reply is taken and dropped) | post with an answer destination, then end the turn; late replies dropped by the answer's matching | REPLACE |
| P5 | parser_service.lm2:203 `Thread\item_to_int\running(asker)` and `Clock\stamp_now\read(...) >= (slot\limit)@` | asker is the current thread (`asked` takes `Thread\ref_lmx\current()` at 152) | the stop; the clock part as P3 | running check STAYS; the clock part REPLACE | STAYS / REPLACE |

### 3.2 Budget starts (clock values written into schedule records)

| id | site | what it does | waits for | mail operation | status |
|---|---|---|---|---|---|
| B1 | translation_service.lm2:133 `Schedule\item_now\wait(schedule Clock\ulong\now())` | starts the service child's budget | the end of the child within its budget | end letter from the child; the budget ends as a stop | REVIEW |
| B2 | parser_service.lm2:47 same | starts the parser child's budget | the end of the child | end letter | REVIEW |
| B3 | executor.lm2:111 same | starts a thread item's budget | the end of the thread | end letter | REVIEW |
| B4 | executor.lm2:166 `renew` (`Schedule\item_now\wait`) | renews an opened executor's budget | a stop (renewed) | stop or keep letter, not a clock write | REVIEW |
| B5 | orphan.lm2:90 `Schedule\item_now\wait(schedule now)` | starts an orphan's budget (`orphan_limit`) | the end or stop of the orphan | end letter; stop | REVIEW |
| S1 | thread.lm2:679, 702 `Schedule\item_now\tick(schedule now)` in `step` and `within` | the scheduler reads the clock and marks a child overdue | a stop decision | the scheduler decides; the stop reaches the child as a letter. If the scheduler writes the child's running flag, that is a cross-thread write | REVIEW (opus) |

### 3.3 Waits for a child's end (joins)

| id | site | what it does | waits for | mail operation | status |
|---|---|---|---|---|---|
| J1 | running_lane.lm2:13 (`reap`), 18 (`join`) via `RunningWork\item\join` | joins the lane | the end of the child | end letter (open: see section 4) | REPLACE |
| J2 | running_work.lm2:29, 55, 91 (`join()`, `RunningWork\item\join`, `Platform\carrier\join(handle)`) | joins the work | the end of the child | end letter | REPLACE |
| J3 | manager_running.lm2:29 `RunningLane\schedule\join` | joins a child at the manager | the end of the child | end letter | REPLACE |
| J4 | orphan.lm2:121 `RunningLane\schedule\join(schedule)` | joins an orphan | the end of the orphan | end letter | REPLACE |
| J5 | platform.lm2:244 `c.pthread_join(handle, c.NULL)` | the C join under `carrier\join` | the end of the C thread | end letter; no C thread | REPLACE (C multithreading) |

### 3.4 Starts (C threads and start checks)

| id | site | what it does | waits for | mail operation | status |
|---|---|---|---|---|---|
| T1 | platform.lm2:231-236 `c.pthread_create` (carrier start) through running_lane.lm2:28-32 `arena_schedule\start`, called from translation_service.lm2:140 and parser_service.lm2:49 | creates an OS thread for the child | none (a start) | the child is a Thread stepped by the scheduler; no OS thread | REPLACE (C multithreading) |
| T2 | translation_service.lm2:143 `(slot\lane)@ = 0` after the start | checks that a lane was made; the comment at 144 says a carrier may have been launched | the start of the child | start letter from the child, not a field read after start | REPLACE |
| T3 | executor.lm2:75 `Thread\item_to_int\enter(parent)`, read in thread.lm2:444-450 | reads the parent's `running` and `success` flags before its turn | go or stop of the turn | start letter from the scheduler; no read of the child's flags | REVIEW |

### 3.5 Shared reads and writes of records

| id | site | what it does | status |
|---|---|---|---|
| R1 | translation_service.lm2:52-58 and 251-266 `Retention\owner_value\read`, `Deliver\record_to_ref_lmx\thread` | owner check of a delivered record | READ (allowed) |
| R2 | translation_packet.lm2:121 `TranslationMap\arena_to_int\owner(packet\map\arena)` | owner check of the map | READ (allowed) |
| X1 | translation_packet.lm2:124 `Deliver\arena_destination_payload\create(packet\donor, asker, packet\payload)` | creates a letter in the donor's arena from the asker | WRITE: must be a send through the mailbox |
| X2 | translation_service.lm2:33 `Records\arena_description_source\write(arena ...)` | writes into `arena` | TO VERIFY: whose arena it is |

### 3.6 Already in the mailbox (allowed as part of Message)

post.lm2: `arena_box_model_match_result\select_owned` (634, non-blocking), `cursor_to_ref_lmx\next` (536), `arena_cursor\take` (563), `box_to_int\enter` (188, the lock inside the mailbox), `arena_box_target_donor` (321) and `arena_box_target_queue` (793) (sends), `Deliver\arena_postman_letter_destination_donor\send`, `ThreadMail\arena_item_target_donor_queue\accept`, `Post\lane\inbox`.

## 4. What the mailbox lacks (revised after the review of opus)

1. No blocking receive is added (opus, 16 December): the turn never suspends at an ask; the reply wait is the sender's wait state, and the work after a reply moves into the answer call or the outcome handler.
2. The end of a child: open; asked to fable_pc by opus. Not closed by a quote, so no end-letter convention is assumed here.
3. The start of a child: the child is run by the executor for its Message identity (no OS thread); to be confirmed with the design note.

## 5. Open items

- The prepare count (56/57 against 60/61). The published callers of `TranslationPacket\arena_roots_entries_number\prepare` are three tests: translation_packet_owner.lm2:38 and 101, translation_packet_smoke.lm2:36, translation_service_start.lm2:157. The lower entry (acceptance.lm2:47 to lower.lm2) starts the parser thread at lower.lm2:37 (T1 path). That lower.lm2 reaches P4 and P5 is not verified. The translated C of the instrumented lower entry will show which chain reaches `prepare`; that check does not need the machine.
- CORE section 7 "The running check" is not in this repository; its wording is taken from opus's relay.

## 6. Correction and dynamic evidence

Added after the miss run (two runs of the translated `LowerCheck\run`, the instrumented base d3ac899dd, runs 20261216-123713 and the native outputs `run_mirun1_lower.txt`, `run_mirun2_lower.txt`).

- Section 5 earlier said that the awaited functions had no caller. That was wrong for the executed program. The generated C reaches them through the lazy link table (`lm_restore_links`), which is a registry of wrappers, not a list of call sites. The executed program does reach the awaited loop.
- The awaited loop ran 106 and 108 times. Every call found the asker running at its first read and returned ok. No call took a timeout or a not-running exit, so the clock branch (P3) decided nothing in these two runs.
- The packet `prepare` was entered 56 and 57 times (the instrumented start lines come about three per call: 168 and 171), with 53 and 54 "owner packet failed" results. The awaited count and the prepare count vary together (106/108 and 56/57). The difference is upstream of both, not in the poll's timing branch.
- Probable cause, not proven: the interleaving of the lowered program's lazy activations with the C threads (the lanes started at T1). Test: run the same translated binary several times and log the order of thread starts and joins, and the count of awaited and prepare calls for each run.
