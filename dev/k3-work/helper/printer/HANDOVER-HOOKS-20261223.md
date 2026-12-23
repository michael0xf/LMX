# Per-hand-over hooks of the printer product, read and checked (helper, 23 December 2026, for fifth)

Source: the workflow `handover-count-hooks` (five read-only analysts, one per count, and one adversarial checker) on the generated C of the
AFTER product (/tmp/k3-coder-fifth-joincases/printer/product/lmx.c, 63349 lines). Nothing was built or run for this note.
Checker verdicts: 47 CONFIRMED, 6 REJECTED, 3 PLAUSIBLE (56 hook checks). The rejected ones are the corrections below.

Per written() call on the success path (the printer case; one copy and one reply per call):

| count | per call | where (lmx.c) | note |
| --- | --- | --- | --- |
| letters sent by the service | 1 (the answer) | answer 63070, postman send 63088, queue 30837, accept 25712 | the request is sent by the caller: 63020 |
| letters crossing the mail | 2 (request, answer) | request 63020; answer 63088 | the request is built at 63018 |
| joins (splice calls) | 2 (JOIN 1: request donor; JOIN 2: reply donor) | splice 8120 and 8142 | 2623 = 2 x 1311 + 1 (one extra join per run, not traced) |
| name-row walks in the donor chain | 1 pass, on the request donor only | names pass in f7d9 (8005) and its hops (8087-8090) | REJECTED: the reply donor holds no name rows, so no names walk on the reply path |
| arena releases (through the release wrapper) | 3 per call (PLAUSIBLE) | 25598 (request donor shell), 25870 (reply donor shell), 63229 (scratch) | 8128, 8136, 8141 only with type rows (gate at 8119) |
| arena opens | request donor 62999, reply donor 63079, scratch 63205 (PLAUSIBLE) | chunk_size create and alignment owner_alloca | the type-rows opens depend on the gate at 8119 |
| interpreter letters (16711, 16802) | 0 | - | REJECTED as reached: l_Tool_arena_launch_run (6477) has no caller, so this product does not run the Interpreter answers |

Not fixable by reading (needs a run with counters at the anchors): cells and records per copy (Count 3: GraphTransfer copy at 63006,
records allocated in the donor inside the copy window); the turns per call (collects, name-index drops, rebuilds, lane ticks, thread
dispatches) which depend on the scheduler; the failure frequencies (copy failure 63220-63223, refused joins 25594 and 25867, answer
failure); whether the request donor has type rows (the gate at 8119).

Next: the counters are placed at these anchors in a copy of the product C and built once, after the helper's current WSL queue
(one translation at a time). Anchors: the joins at 8120 and 8142; the letters at 63020 and 63088; the names pass at 8005; the
releases at 25598, 25870 and 63229; the opens at 62999, 63079 and 63205; the copy at 63006.
