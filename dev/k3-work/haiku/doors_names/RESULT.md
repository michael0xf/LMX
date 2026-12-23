# The eight c.lmx_thread_current cases through fifth's doors interpreter (haiku, 23 December 2026, for fifth)

**Tree.** main's kernel `e356eeb3c` (the fixed tree; the interpreter of 2291210b0 and e356eeb3c is the same) with fifth's
`dev/k3-work/fifth/doors/kernel/interpreter.lm2` laid over it (+15 lines, nothing removed). Generation 1: j154's product; generations 2, 3
and 4 translated; 3 and 4 equal (C and text). Wrapper: mac-haiku's `acceptance_run.lm2` with one change, the call of `Tool`'s read follows
the current signature (`acceptance_run_fixed.lm2`). Harness: `run_cases.py` (mac-haiku). The eight rows of `eight_e356.tsv`.
Instrumented in the scratch copy only (never committed): the refusal of a name prints the name (`instrument.py`), and the refusal of a
pointer prints the first name of its path (`instrument_pointer.py`).

**Result: 8 of 8 `note`, none passes as a value.** Each case now refuses with the same next refusal:
«a pointer to what the interpreter holds no record of», name `item`.

| case | now | next refusal | name |
|---|---|---|---|
| parser_service | refused: a pointer to what the interpreter holds no record of | `Thread\item_to_ref_KernelArena\arena(item)` (thread.lm2:91–95), first reached at parser_service.lm2:15 | item |
| running | the same | the same callee, first reached at running.lm2:255 (owner_check) | item |
| executor | the same | the same, first reached at executor.lm2:34 | item |
| executor_mail | the same | the same, first reached at executor_mail.lm2:59 | item |
| executor_close_deferred | the same | the same, first reached at executor.lm2:414 | item |
| enter_probe | the same | the same, first reached at enter_probe.lm2:9 | item |
| branch_copy | the same | the same, first reached at branch_copy.lm2:15 | item |
| service_text | the same | the same, first reached at service_text.lm2:23 | item |

**What it means.** The door `c.lmx_thread_current` is answered now (`Thread\ref_lmx\current()` gives the current Thread, known), and the
interpreter goes on to the first use of that Thread: `Thread\item_to_ref_KernelArena\arena(item)` reads the Thread's record through the
pointer, and the interpreter holds no record of it in its arena (the pointer is into the executor's arena). The refusal is that dereference,
not the door. Before the fifth's branch it was the door's name; now it is the first dereference.

The first run of this check refused the wrapper's call of Tool's read (the first refusal line of the translator, "the call leaves out an
input ... settled_out"; the earlier tails of the output hid it). The fixed wrapper translates; its one change is in `acceptance_run_fixed.lm2`.

**Files.** `doors_run.sh` (the run), `instrument_pointer.py`, `eight_e356.tsv`, `acceptance_run_fixed.lm2`. Harness output in WSL
(scratch): `/tmp/k3-doors-ptr-185616` (`table.tsv`, `harness.out`, `runs/`).
