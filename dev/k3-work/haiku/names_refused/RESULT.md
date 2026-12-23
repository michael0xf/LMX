# The names that the interpreter refuses, eleven acceptance cases (haiku, 23 December 2026, for fifth)

**Run.** A scratch copy of main's kernel `97f9f1ea9` (never committed). In it, `kernel/interpreter.lm2` `computed` prints the name before the refusal
«a name that no place of the method has is not interpreted yet» (`instrument.py`). Generation 3 of that copy: products 2, 3 and 4 by the seed tool; 3 and 4
equal (C and text). Wrapper `acceptance-run` built as mac-haiku's `build_wrapper.sh` does (Linux flags, no Mac paths). `run_cases.py` (mac-haiku) over the
eleven rows of `eleven.tsv`. Result: 11 of 11 `note` (this refusal), 34 s, no crash, no hang. Files in WSL (scratch, not committed):
`/tmp/k3-names-175456` (`table.tsv`, `harness.out`, `runs/`).

**Result.** The name is the one the instrumented copy printed. The locations were read from the sources of that copy.

| case | name printed | where the name stands | first call of the case that reaches it | what it is |
|---|---|---|---|---|
| parser_service | `c.lmx_thread_current` | kernel `thread.lm2:25` (read, `Thread\ref_lmx\current`); written at `thread.lm2:30` (`Thread\item\make_current`); declared `thread_tls.lm2:3` | `parser_service.lm2:15` (`ParserServiceCheck\run`) | something else: a C place (door `c.`, thread-local), read by a kernel method |
| running | `c.lmx_thread_current` | the same kernel lines | `running.lm2:255` (`RunningCheck\owner_check`), called by `RunningCheck\run` at `:134` | the same |
| executor | `c.lmx_thread_current` | the same kernel lines | `executor.lm2:34` (`ExecutorCheck\R0`) | the same |
| executor_mail | `c.lmx_thread_current` | the same kernel lines | `executor_mail.lm2:59` (`ExecutorMailCheck\run`) | the same |
| executor_close_deferred (entry `ExecutorCheck\watchdog\run`) | `c.lmx_thread_current` | the same kernel lines | `executor.lm2:414` (`watchdog\run`) | the same |
| enter_probe | `c.lmx_thread_current` | the same kernel lines | `enter_probe.lm2:9` (`EnterProbe\run`) | the same |
| branch_copy | `c.lmx_thread_current` | the same kernel lines | `branch_copy.lm2:15` (`BranchCopy\run`) | the same |
| service_text | `c.lmx_thread_current` | the same kernel lines | `service_text.lm2:23` (`ServiceTextCheck\run`) | the same |
| thread_stack | `c.lmx_stack_low` | kernel `platform.lm2:164–169` (method `Platform\stack_left\read`); declared `thread_tls.lm2:6` | `thread_stack.lm2:33` (`ThreadStackCheck\run`) → `:19` (`ThreadStackCheck\reach\run`) | something else: a C place (door `c.`), read by a kernel method |
| places_context | `x` | the case file: `places_context.lm2:34` (`context: x :int` of group `context_callee`), read at `:37` (`before :int x` in `context_callee\work`) | `places_context.lm2:78` (`PlacesContextCheck\run`) → `:12` (`context_call\run`) → `:37` | block type: a name of the group's `context:` block; the method's own places do not have it |
| context_type_block | `x` | the case file: `context_type_block.lm2:6` (`context: int: x y` of group `Callee`), read at `:9` (`return: x * 10 + y` in `Callee\work`) | `context_type_block.lm2:17` (`ContextTypeBlock\run`) → `Callee\work` `:9` | block type: the same kind |

**Notes.**
- The eight `c.lmx_thread_current` cases do not write the C name in their files. They call `Thread\ref_lmx\current()` (or `Thread\item\make_current`,
  which writes it), and the refusal comes from the kernel's read. The column «first call» is the first such call in the order of the entry's body, read from
  the bodies (no trace was run). Calls that come later in a body (for example `running.lm2:12`, `:27`, `:46`, `:149`) are not the first.
- `places_context` and `thread_stack`: the entries of the table are direct `run` methods (`PlacesContextCheck\run` at `places_context.lm2:75`,
  `ThreadStackCheck\run` at `thread_stack.lm2:32`).
- The case files wrap their classes in `immutable:`; the paths above drop that label.
- `x` in the two block cases is the name of a `context:` block of a group, read in one of the group's methods. The refusal says the method has no place
  of that name; the rule that makes the group's block names visible to the method is not read here.
- The instrumented copy and its build are reproducible: `names_run.sh` (this folder) with the archive of `97f9f1ea9` (`lmx-dev/kernel-3`, `tools/lmx_dev`).
