# Design: the Message wake-up (16 December 2026) — not coded yet

> Withdrawn by the author on 17 December 2026: «пока не надо лишних механизмов … ребенок должен дергать свой атом у родителя периодически -- он не может долго спать» (LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md). The wake-up design below is not to be built.

Status: design only, sent to Opus before any code. The sleeps listed here are a known breach of the mail design
in CORE §7 (docs/spec/CORE.md). Its lines that the sleeps breach, exactly as they stand (lines 693-699, 702-705, 713-714):

> **Mail is the only synchronization.** No lock exists anywhere in the kernel except in the mail. Kernel code
> does not use C multithreading: it is written directly with Message, the layer over the chosen C
> implementations. Threads share data only for reading: several Threads may read the same arrays, and none
> writes them. Mail costs little against the work it carries, because asynchrony is appropriate only for
> fairly large Structures that are actors themselves. When mail seems to slow execution down, the cause is
> investigated; a lock or a C thread primitive is never a substitute
> ([the author's words, 16 December 2026](../../LMX_blog/2026-12-16-mail-only-synchronization.md)).
>
> […]
>
> **A parent learns of a child's end from its control cells, not from a letter or a wait.** In its own turn
> the parent's scheduler checks the control state of its direct children
> ([completion and supervision](../../html/LMX_semantics.en.md#lifecycle)); it sends no Message to read that
> state and does not wait synchronously. `running` and `success` do not prove the end. The cell for settling is
>
> […]
>
> ([one owner, one active turn](../../html/LMX_semantics.en.md#messages)). Kernel code does not wait for an OS
> thread with a join.

The author's words of 16 December 2026 that CORE §7 cites (LMX_blog/2026-12-16-mail-only-synchronization.md, lines 6, 10, 14):

> продолжайте, сообщи когда найдёте причину замедления, и фиксите такое сразу. Запомни что никаких локов кроме как в почте нигде в ядре нет.
> Не используйте Си-многопоточность, то есть сразу пишите в Message которая надстройка над выбранными Си реаизациями
> Даже если кажется что это замедляет -- надо разбираться почему (я не верю, тут нет задач совместного доступа в массивы и тп)

The rule that waiting is a wake-up inside Message is Opus's design rule of 16 December ("Rules of Opus" below, item 1).
It is not a sentence of CORE §7: a search of docs/spec for wake-up and wait finds none.
They stay in the join slice (decision of Opus, 16 December) and go in the next slice.

## Rule

A thread with nothing to do waits on its own Message. A letter posted to it, or the end of one of its children,
wakes it. The wait and the wake-up are C primitives used only inside Message; kernel code calls Message's wait and
signal, never a C primitive. A wait has a timeout taken from a clock value (the limits of the schedules), so the
wait never blocks past the limit it already has.

## Sites (the breach)

1. RunningLane payload begin (running_lane.lm2): the lane's loop steps its child, and when the child waits it
   sleeps 1 ms (Platform ms) and steps again. The wait becomes Message wait with the child's limit; a letter to the
   child, or the child's end (relinquish), signals it.
2. Settle translation_service (translation_service.lm2, the awaited poll near lines 70-97): a reply wait polls
   select_owned with a 1 ms sleep and a clock limit. The wait becomes Message wait on the asker; the reply's
   posting signals it.
3. Settle parser_service (parser_service.lm2, the awaited poll near lines 185-207): the same shape as 2.

## Primitive per platform branch (inside Message only)

- win (LMX_LOWER_TARGET=win, platform.lm2 os win): an Event per Message: CreateEvent at the Message's creation,
  SetEvent on a post or on a child's end, WaitForSingleObject with the timeout in milliseconds in Message's wait.
- default (posix): a condition variable and its mutex per Message: pthread_cond_timedwait with the timeout, and
  pthread_cond_signal on a post or a child's end.

The Message keeps one flag per wait ("something arrived since the last check"); the waiter checks the flag under the
Message's own mutex (or after the event) before it waits again, so a post between a check and a wait is not lost.

## Open points for Opus

- The Message's mutex is a lock inside Message, which the mail design allows only as the Message's own primitive
  (no locks elsewhere). Confirm that a lock inside Message, and only there, is the intended reading.
- The Event or the condition variable is created in Message's create and freed with the Message's arena.
- The pacing of a lane with a running child (not waiting) stays a step loop without a wait.

## Callers of the two polls (checked 16 December, at 073f5d72c)

Translation poll: `TranslationService\arena_asker_service_number_result\awaited` (translation_service.lm2:63–98, the
sleep at line 96). No kernel caller. Its callers are two test drivers: `tests/translation_service_start.lm2:109` and
`:163`, which wait for the reply synchronously. Restructure: the driver posts its packet and returns; the reply is taken
by an answer call in a later turn of the driver.

Parser poll: `ParserService\arena_asker_service_number\awaited` (parser_service.lm2:185–206, the sleep at line 205).
One kernel path: `sys\fromLmx` (sys.lm2:13–17) → `ParserService\arena_text_count\read` (parser_service.lm2:141) →
`asked` (parser_service.lm2:151) → `awaited`. Test driver: `tests/parser_service.lm2:84` calls `asked` directly.

`sys\fromLmx` is the language operation that reads a source text into a graph. Its comment in sys.lm2 says it gives 0
"where … the thread's turn limit passes". So a program that calls it gets the graph, or 0, from that same call: the
parser's wait is part of a language-visible contract, not only of the kernel.

## Decision for Opus (not coded)

Under "no blocking receive; replies are answer calls that run in their own turns" (Opus, 16 December; this sentence was
not found verbatim by a search of docs/spec and lmx-dev/redesign on 16 December), the parser site has two readings:

(a) `sys\fromLmx` returns a pending value in the same call; the program takes the graph by an answer call in a later
turn. This changes the contract of `sys\fromLmx` as a program sees it.
(b) `sys\fromLmx` keeps its synchronous contract, and its wait becomes a Message wait for the reply letter (the same
primitive as site 1). This is a blocking receive inside Message, which the quoted rule forbids as written.

A language ruling needs its spec text quoted first (get_spec_rule) and the interpretive question put to fable_pc. Until
the decision, site 3 and the translation drivers stay as they are. Site 1 (the lane) can be coded after the H gate.

## Update, 16 December (after Opus's review and decision)

Corrections. The rule behind the reply waits is in html/LMX_semantics.en.md, section 15.11.3 (line 3001 in the handoff
worktree): "The recipient executes the incoming call; the sender executes answer calls and outcome handlers, each in its
own serial turns." Section 15.11.1 (line 2979) makes the wait state the sender's, and line 2625 says a blocked current
turn cannot wait for its own future reply. The earlier note said this sentence was not found; the search had used the
wrong words. The commit 273452798 is not in this line of history; it is the design note DESIGN-MAIL-WAITS-20261216.md on
another line. The note of this line is 276485693.

Decision of Opus for the parser (option c): sys\fromLmx keeps its contract. It creates the parser as an inline child
of the caller's turn. The caller's turn drives the parser's turns on its own lane, as the manager steps any inline
child, until the parser ends or the turn limit passes; then the caller settles it (acquire read of handoff_ready) and
takes the graph by ordinary adoption, or gets 0 at the limit. Nothing waits on another lane and nothing sleeps. The
translation service has test drivers only: drive it inline the same way, or restructure them as answer calls.

Every wait, sleep and lock in kernel-3 (checked by grep at 276485693):

| site | today | design |
|---|---|---|
| running_lane.lm2:66 | lane pacing, 1 ms sleep | site 1: a Message wait with the child's limit, signaled by a post to the child or its end |
| translation_service.lm2:96 | reply poll, 1 ms sleep; no kernel caller | the test drivers (translation_service_start.lm2:109, :163) drive it inline or answer call |
| parser_service.lm2:205 | reply poll, reached from sys\fromLmx (sys.lm2:17) | option (c): no poll; the parser is an inline child |
| settle.lm2:76 | one_level loops (`while: live != 0`, line 40) and sleeps 1 ms between passes while a child's lane is live | return deferred; the caller's next step retries (the parent reads handoff_ready with acquire in its own step) |
| process_deadline.lm2:91 | the watchdog sleeps in steps of up to 10 ms until its deadline or its signal | a Message wait with the deadline, signaled by the disarm |
| executor.lm2:228 | the run loop of R0 sleeps 1 ms between steps | under (c) it is the inline driver: its steps are the child's work, so the sleep goes |
| post.lm2:214 | mailbox monitor: after 64 failed exchanges on monitor_held it yields with a 0 ms sleep (a spin inside the mail) | for Opus: the spin is a lock; it moves into the Message primitive or goes |
| platform.lm2:140–146 (win c.Sleep), 202–208 (posix c.nanosleep) | the millisecond primitives | only inside Message (the rule of Opus) |

Test-side sleeps, restructured with the test slice: running.lm2 lines 191, 195, 216, 221, 225, 239, 335, 339, 453;
running_loop.lm2:24; running_message.lm2:23; running_reply.lm2 lines 15, 21, 33, 70, 102, 110.

Not coded. The coding waits for the H gate, as Opus ordered; site 1 and the settle change are the next slice.

## Rules of Opus for the sleep sites (16 December, after the update above)

1. Waiting is a wake-up inside Message: a Message wait with a timeout taken from the clock; a posted letter or a child's end signals it.
2. Not ready means deferred: the caller retries in its next step (settle.lm2:76; the parent reads handoff_ready with acquire in its own step).
3. The millisecond primitives are called only from Message; the probe checks that no kernel module outside Message calls them.
4. post.lm2:214 (the spin on monitor_held with a 0 ms yield): one primitive, Message's own mutex or Event; no spin and no yield remain.
5. executor.lm2:228 goes with option (c) and the lane wake-up.
6. process_deadline.lm2:91: a Message wait with the deadline as its timeout.

## Test sleeps: draft classification (for the wake-up slice; the code change waits for the H gate)

| site | what it does now | class | change in the wake-up slice |
|---|---|---|---|
| running.lm2:191 | waits for the lane's end, bound 2000 ms, 1 ms sleep per check | wait | a bounded Message wait on the lane's end; sleep removed |
| running.lm2:195 | retries the lane's join while deferred, 1 ms sleep | pacing a join | one join after the lane's end wake-up; sleep removed |
| running.lm2:216 | 300 ms pause before a deadline check (purpose to confirm) | wait for the deadline | a Message wait with the due deadline as timeout |
| running.lm2:221 | 75 ms pause before the work starts (purpose to confirm) | wait for the deadline | a Message wait with the due deadline as timeout |
| running.lm2:225 | retries the work's join while deferred, 1 ms | pacing a join | one join after the work's end wake-up |
| running.lm2:239 | retries the join of each of three rounds, 1 ms | pacing a join | one join per round after its end wake-up |
| running.lm2:335 | waits for the lane's end, bound 2000 ms | wait | a bounded Message wait on the lane's end |
| running.lm2:339 | retries the lane's join while deferred | pacing a join | one join after the lane's end wake-up |
| running.lm2:453 | sleeps 100 ms in a loop until the watchdog aborts | wait for the watchdog | a Message wait with the deadline; the watchdog's abort ends it |
| running_loop.lm2:24 | retries the join while deferred | pacing a join | one join after the work's end wake-up |
| running_message.lm2:23 | retries the join while deferred | pacing a join | one join after the work's end wake-up |
| running_reply.lm2:15, 21 | spins until the test releases a gate flag | barrier | a Message wait; the release posts a letter to the waiter |
| running_reply.lm2:33 | waits up to 5000 ms for running = 0 | bounded wait | a bounded Message wait |
| running_reply.lm2:70, 102, 110 | retries the reply's join while deferred | pacing a join | one join after the reply's wake-up |

Nothing in this table is changed in this commit.
