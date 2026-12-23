# The check of `running` in loops, slice 2 of the stop (texts, 23 December 2026)

Agreed with opus and fable_pc (the end of dev/k3-actors/fable/RUNNING-CHECK-TODAY-20261223.md). Written and built on the Mac, 23 December, over 539cefe6e and slice 1: three generations equal
(C bf0430af394fe9bb), no budget in the kernel's own C, its five cases and the related ones pass. Not tried: win32, Linux, the cost.

- **Where:** the loops of the program, never those of the system. A stop is taken between the operations of the program, where every record is whole.
- **The obligation:** where an operation of the system calls the program's code (the interpreter, a `test`, later a callback), its own records are
  whole at that call and it holds no lock: a leap from the program's code passes that frame without returning to it.
- **The form,** one level: a signed local `lm_work` of the activation; at the head of the body `lm_work -= WEIGHT; if (lm_work < 0) lm_work = poll();`.
  poll() stands out of line: it reads the flag through the Thread, leaps when it is 0 (the way of sys.endturn), answers W. `break` and `continue`
  are untouched; nested loops of a method share the local.
- **W** begins at 10000 operations; W and the weights stand in one place; haiku measures, beside the kernel just before the slice.
- **The fact** that tells the system from the program is fable_pc's: the recipe. `components:` is the system, the folders of `program:` and the program's
  file are the program. The tool reads the first as one text, keeps the number of root cells it gave (`KernelArena system_end`), then the others.

## Files

`apply.py` lays it over a kernel with slice 1: layout, thread (`poll`, `work_to_int\again`), walk (`polled`, `system_method`, `weight`), tool (the reading).
W and the weights: thread.lm2, group `poll`. The recipe of a case with `program: test`: dev/k3-work/texts/tools/lmx_dev/prepare_case.sh.

## Cases

- an endless loop, stopped from outside; `continue` in an endless loop; a loop in a loop;
- a loop whose body calls a kernel method that loops long: stopped after it, not in it;
- a loop that ends by itself: its answer unchanged; the kernel's C unchanged but for poll().

Later: a counted loop with a small known number of turns is charged once before it starts (slice 3); the entry of a method on a cycle of calls (slice 4).
