# Root as an owner of places (plan 33; coder; for kernel 225)

Rule (opus, 26 December): the root is an owner as any other Structure. A place of it that a method reads or writes is reached as a place of an outer level: number, pointer, Array, a value the root computes at the declaration.

## What `apply_rootowner.py` does (over 224)
The root hands down, as hidden inputs, only:
- a place some statement writes by its name (`:=` and its family, `++`, `--`, `\name :=`) or takes the address of (`@`); a store through a pointer leaves the pointer as it was;
- a place whose value the root computes at the declaration (the graph holds no written value of it);
- every Array of the root (by its own name it was no C variable in any method: `xs :[3]int [1 2 3]` did not build even for `Probe\run`).

A place with a written value that nobody writes is read as before. The kernel's root has no such place, so the kernel's own C does not change.

The list is made once (`state_root_place_to_size_t\next`), and five places that go over the owners above take the root by it: the header (`unit.lm2`), the call, the names of outer Arrays (`state_group_text_to_int_arrays`), the reference to a method, and `spot`, which no longer copies such a place from the graph. The code of the root has no group (`state\group = 0`): in the call writer its caller is the root itself.

## Decided (26 December, opus; fable_pc confirms)
While the code of the root runs, its activation is the active owner: a method reads and writes the root's place (LMX_semantics 17.2, 17.3.4); the cell of the graph keeps its value, and `\k` reads it (17.3.9). The rows `root_write`, `root_once`, `root_slot` of 24 December carry the new expectations. When the code of the root has ended, a method started by a letter or an entry from C begins from the graph: no row yet.

## Two traps
- The names a program writes are gathered by going down frames, groups, brackets and declarations only. Going into records as well never ends.
- The header must not ask `printed` of the root: that prints the whole program once for each method. The first build did not finish in 30 minutes, and only the second product, which runs native code, showed it.

## Not done here
- A method that takes a place of the root and is used as an entry of a letter or in another Thread: no R0 frame is there to hand it (opus: such a call keeps the copy).
- Input `context:` of an Array of an owner: as before.
