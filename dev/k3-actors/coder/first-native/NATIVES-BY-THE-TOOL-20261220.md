# The natives that stay, by the tool: the first list of refused forms (20 December 2026, 08:30)

Proof 5 of the table (dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md, sections 3 and 4, row 7; the lead's order of 07:57): every
native that stays is translated by generation 2 — the tool — with the exit it has from the bootstrap. The tool is the producer; the
driver stands outside `lmx-dev/bootstrap`. «Its first list of refused forms is worth more than its completeness.»

**The run.** [natives_by_tool_wsl.sh](natives_by_tool_wsl.sh), inside WSL: eleven cases — mail, executor, executor_mail, thread,
running, callback, collect_current, ownership, thread_leave, running_message, child — each in a generated folder with the 113 files
of the kernel, the test as a component of its own, the recipe (`components: kernel test`) and a program file of ONE root line (the
entry of the acceptance driver, `lmx-dev/bootstrap/check_kernel_draft.py`). The binary of the tool: generation 2 of the tree
coder-unit at 2fb1480cc (main 6a403d5d0 + the seam's answer of refusals), sha256 c300b04c…eda0. Each case: five seconds, about
80 MiB.

**The result: 0 of 11 give a C.** The tool answers 11 on every case and writes no product, and says why: 20 forms the walk does not
write, with the method each stands in, and two refusals of the unit's text after the walk. Before 2fb1480cc the walk's refusals
were silent: the same eleven cases said one line each (the refusal of the unit's text) or nothing, and the arrays case wrote a C
with a hole in it.

| the form the walk does not write | the methods it stands in (the cases, where not all) | in how many cases |
| --- | --- | --- |
| `name API` | Deliver\arena_postman_registry\create (mail); Manager\arena_owner\create (callback, child, collect_current, executor, executor_mail, mail, ownership, running, thread, thread_leave); Post\arena\create (callback, child, collect_current, executor, executor_mail, mail, ownership, running, thread, thread_leave) | 10 |
| `path_end API` | MailCheck\canonical_arena_thread_box\relay (mail); Thread\arena_graph_limit_view\create (callback, child, collect_current, executor, executor_mail, mail, ownership, running, thread, thread_leave) | 10 |
| `cast graph` | Thread\arena_item_graph_mail_schedule_view\bind (callback, child, collect_current, executor, executor_mail, mail, ownership, running, thread, thread_leave) | 10 |
| `path_end run` | Deliver\arena_limit\create (mail); OwnershipCheck\canonical_to_int\run_merge (ownership); OwnershipCheck\canonical_to_int\run_outside (ownership); Thread\arena_item\open_context (callback, executor_mail, mail, thread) | 5 |
| `block_member item` | RunningWork\item\thread_done (executor, executor_mail, ownership, running, running_message, thread) | 6 |
| `path_end begin` | RunningLane\arena_schedule\start (executor, executor_mail, running); RunningWork\arena_entry_argument\prepare (running_message) | 4 |
| `path_other round` | Manager\item_ticks_now\round (executor, executor_mail, ownership, thread) | 4 |
| `path_end watch` | ProcessDeadline\arena_deadline\arm (executor, executor_mail, running) | 3 |
| `cast status` | Platform\os\default\carrier_callback\start (executor, executor_mail, running) | 3 |
| `cast 1` | Callback\packet\enter (callback); Calls\arena_graph_row_result\call (ownership) | 2 |
| `path_end serve` | ParserService\arena_thread\start (executor, executor_mail) | 2 |
| `declaration_form 0` | CallbackCheck\exercise\run (callback) | 1 |
| `declaration_form 2` | CallbackCheck\nested\run (callback) | 1 |
| `name ThreadCheck` | ExecutorCheck\R0 (executor) | 1 |
| `declaration_form 23` | ExecutorMailCheck\run (executor_mail) | 1 |
| `path_end accept` | MailCheck\canonical_arena_thread_box\selection (mail) | 1 |
| `path_end read` | OwnershipCheck\canonical_to_int\run_shared_root (ownership) | 1 |
| `declaration_form 19` | RunningCheck\run (running) | 1 |
| `call_method half` | Clock\deadline_now_to_int\passed (running) | 1 |
| `path_level answer` | ThreadCheck\canonical\boundaries (thread) | 1 |

| what was said after the walk, of the unit's text or of its reading | in the cases |
| --- | --- |
| the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice | 9: callback, child, collect_current, executor_mail, mail, ownership, running, running_message, thread_leave |
| the reader refuses the methods of the unit as the walk left it: an expression that the rules of the operations refuse (line 61, column 14) | 2: executor, thread |

The cases, with the number of lines the tool said on each: callback 19; child 11; collect_current 11; executor 24; executor_mail 27;
mail 21; ownership 23; running 23; running_message 7; thread 18; thread_leave 11. Everything the tool said, every line once with its
count: 52 lines.

**Three forms found by reading the kept unit** (`LMX_TOOL_KEEP_UNIT` names a folder; the unit is kept before the diagnostics):

1. A cast to a door TYPE. The source, kernel/platform.lm2:308: `interval\tv_sec := (cast: (c.time_t) (ms / 1000U))`. In the unit as the
   walk wrote it: `(@interval)\tv_sec := ((cast: (c.time_t) (ms / 1000U))),`. L1Unit's reading of the unit refuses it: «a cast TYPE
   that is not one system TYPE name is not written in this slice», at the name `cast`. Nine cases; the other two (executor, thread)
   are stopped before it by the refusal of the reader in the second table.
   The line stands in `Platform\…\milliseconds`, which every native reaches that starts a Thread; Sonnet's d4c6c3faf makes the
   walk WRITE the cast into the unit, and the reading of the unit refuses it still.
2. A local declared by a TYPE-first line whose TYPE is a door. The source, kernel/platform.lm2:307:
   `c.timespec: interval := sys.c\zero(c.timespec)`. In the unit: `interval :c.timespec sys\c\zero(c.timespec)`. The tool says «a type
   has no C header spelling», at the name `:@KernelLmx`. This is what the ownership case answered before the walk's refusals were
   shown (the run with generation 2 of coder-switch, without 2fb1480cc); the other ten answered the first form.
3. A call whose callee is a module of the test file from the root line of the program: `CallbackCheck\check\run()` — «a form is not
   written yet: frame_nogroup CallbackCheck», in the root of the file, the code of the root, R0. Seen once, on the first pass of the
   driver, with a program file that was not the one meant (the `echo` of sh had turned `\c` of the path into an escape); with the
   program file right the case answers the forms of the table. It is written here so that nobody looks for it again.

**What the tool does not say yet, and should:** the place of a refusal of the unit's TEXT — the second reading, by L1Unit and the
Reader — is given as a name only («at the name cast»), with no file, no line and no method: the names of the second graph are not
interned in the table by addresses that the tool's report reads. The three forms above were found by reading two kept units.

**To run it again** (inside WSL):

    sh dev/k3-actors/coder/first-native/natives_by_tool_wsl.sh <the checkout> <the binary of the tool> /tmp/k3-coder-natives-<n>

and `natives_list.py <the folder of the cases> <the markdown>` makes the two tables from what the tool said (`<case>/tool.out`).
