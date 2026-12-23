# The check of `running` in loops, slice 2 of the stop (texts, 23 December 2026)

Agreed with opus and fable_pc (the end of dev/k3-actors/fable/RUNNING-CHECK-TODAY-20261223.md). Not written yet.

- **Where:** the loops of the program, never those of the system. A stop is taken between the operations of the program, where every record is whole.
- **The obligation:** where an operation of the system calls the program's code (the interpreter, a `test`, later a callback), its own records are
  whole at that call and it holds no lock: a leap from the program's code passes that frame without returning to it.
- **The form,** one level: a signed local `lm_work` of the activation; at the head of the body `lm_work -= WEIGHT; if (lm_work < 0) lm_work = poll();`.
  poll() stands out of line: it reads the flag through the Thread, leaps when it is 0 (the way of sys.endturn), answers W. `break` and `continue`
  are untouched; nested loops of a method share the local.
- **W** begins at 10000 operations; W and the weights stand in one place; haiku measures, beside the kernel just before the slice.
- **The fact** that tells the system from the program (proposed, fable_pc has it): the system is the component that holds the module Stub.

## Where it goes in the kernel (539cefe6e)

- walk.lm2, `state_slot_indent_text_to_int\statement_once`: `said = Builder\cells\word_while`; after the condition's line and before the first statement
  of the body the two lines of the check.
- The declaration of `lm_work` at the head of a method that holds such a loop.
- tool.lm2:406-470, `arena_components_folder_path_whole_index_root\read`: the components are joined into ONE text and read at once, so which cell of the
  root came from which component is not kept. The program's file is read apart, by `Builder\...\continued`; the components can be read the same way, one
  after another, and the ends of their ranges kept. Mind the line of a refusal: `locate` counts in the joined text.
- The range goes to the walk by the way of `unchanged` (tool.lm2:541, translator.lm2:422-456, unit.lm2).

## Cases

- an endless loop, stopped from outside; `continue` in an endless loop; a loop in a loop;
- a loop whose body calls a kernel method that loops long: stopped after it, not in it;
- a loop that ends by itself: its answer unchanged; the kernel's C unchanged but for poll().

Later: a counted loop with a small known number of turns is charged once before it starts (slice 3); the entry of a method on a cycle of calls (slice 4).
