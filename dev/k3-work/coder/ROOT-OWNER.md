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
While the code of the root runs, its activation is the active owner: a method reads and writes the root's place (LMX_semantics 17.2, 17.3.4); the cell of the graph keeps its value, and `\k` reads it (17.3.9). The rows `root_write`, `root_once`, `root_slot` of 24 December carry the new expectations. When the code of the root has ended, a method started by a letter or an entry from C begins from the graph (Letters below; no entry from C yet).

## Letters (no frame of the root)
A letter finds no active frame, so the method begins a place of its own from the graph, and what it writes stays in its call.
- To the program's own Thread this stood already (224): `root_letter_read`, `root_letter_write`.
- To a worker (`sys.thread(@S)`) the root's cells were not in the copy: the owners above S are links that hold only what the copy holds already. `apply_threadfree.py`: `copy_free` also copies, by the same map, the cells above S that the methods of S read by a free name (the nearest of each name; `independent` stops the search). Copies for letters and `copy` are untouched. Rows `root_worker_*`.
- Found, not mine: `sys.thread(@G\Taker)` is refused (a call of a method reached through a path); `independent:` on a declaration does not cut a name for a direct call.

## Where a place is a plain C value (for a composed `merge` held in an owner's places, plan of 227)
- A place of the root is a C local of R0; a method gets its address: `KernelLmx *` for an Array, else the C spelling of the TYPE (`int *`, `KernelLmx **`). The type and so the size are fixed where the header is written (`unit.lm2`, `state_holder_up_text_to_int\hidden`) and where the call passes the address (`walk.lm2`, the call writer's `hidden:`).
- It is filled when R0's statement runs, in the order of the root's statements, not at the first access. A place composed at its first access needs its own test of filling there.

## Two traps
- The names a program writes are gathered by going down frames, groups, brackets and declarations only. Going into records as well never ends.
- The header must not ask `printed` of the root: that prints the whole program once for each method. The first build did not finish in 30 minutes, and only the second product, which runs native code, showed it.

## Not done here
- An entry from C into a method that takes a place of the root: a reference to such a method is refused as hidden; there is no form that fills it from the graph.
- Input `context:` of an Array of an owner: as before.
