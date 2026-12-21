# sonnet — files on top of main (BASE)

Written against BASE (607c39bb7). Steps 1 to 4 of the leaving of the old road are on main (67a690eb3, d8bbe80d0, 48a16ba91, 1fff5fa5a). The folder holds (c), the callback carrier, verified by generations EQUAL and the texts of the program EQUAL:

- `kernel/callback.lm2`: the carrier of a thread, or of a synchronous entry that has no Thread of its own — `Callback\carrier\make` (the packet in the arena of the current Thread, a root of that arena until it is retired, no Thread made current), `Callback\packet\run`, `arm`, `disarm`, `done`, `retire` (the gates of the C packet: threaded, thread_done, atomics through `Memory\flag`), `Callback\thread_entry\posix` (the OS thread routine, an LMX method of the C signature `void *f(void *)`); the owner maker fills the three new fields.
- `kernel/layout.lm2`: `CallbackFields` has `threaded`, `thread_done`, `home`; `WalkState` has `alias_owner`, `type_mark` (from before).
- `kernel/walk.lm2`: the BRIDGE of the callback carrier, until the Python bootstrap leaves (the sentence stands over `state_label_to_ref_lmx`): the kernel keeps `sys.c\callback(entry payload)`, `c.lmx_callback_arm|disarm|done|release|call`, `c.lmx_callback_posix` (the bootstrap gives them its own C runtime) and the walk maps them for the translator's route to the methods of `Callback`; that table of names leaves in the same commit as the bootstrap. Also: a typed block of ONE assignment member (`@: callback := v`) is the Frame `@` over the assignment, not two pointer levels; a cast to a POINTER to a C TYPE (`(cast: (@c.pthread_t) x)`); a block that only declares and is named by a word of the system (`size_t: deadline now`) is no Structure for a path (it hid the group `Clock\size_t`).
- `tests/callback.lm2`: the case `gates` (arm, not done, retire refused, run, done, retire).
- `tools/lmx_dev/acceptance_by_tool_wsl.sh`: `--env-launch` runs a generation 1, which takes its four launch values from `LMX_TOOL_*`.

What is still refused in the 14 carrier cases is not the carrier: the declaration with a PATH TYPE (`entry :@Calls\Host`) is read by the Reader as three atoms (Haiku's mend), and the `c.` cast TYPE of the L1 writer (Haiku's bridge 1).

The inventory of the old road: `OLD-ROAD-INVENTORY.md` (its steps are done).

## The one-pass walk (21 December)

- `kernel/walk.lm2` + `kernel/layout.lm2`: the scan of a list of the CODE no longer reads it from its first cell for every name: `ScopeIndex` (layout) holds, for a list of 16 cells or more, the cells that declare each name, made at the first search of the list and kept in `state\scopes` (32 lists at once, the least recently used goes); `Walk\state_container_to_ref_index\get`, `state_index_to_int` (fill, cell), `state_container_cell_to_int\visit` (the one cell read as before), `state_slot_kind_to_int\declaring` (what `headed` tells by the head alone). The time of one method of N statements, by the tool: N=3200 112.5 s before, 12.3 s after (N=100 9.8 s: flat).
- The owner rule: a call from a method that is no lower than the owner of the callee's places passes them as the author says («Незаполненный вход вызова читает своё место графа»), for a group as for the module (`hidden`, `foreign`).
- A place named by a word of the language or of C (`short`) is refused by its name: `local_is_a_word`.
- Tests: `tests/array_commit.lm2` (`short` -> `shortened`), `tests/memory.lm2` (`independent`, `immutable` -> `first_branch`, `second_branch`).
- Not mine, still open: Unit\state_list_key (unit.lm2:917) is the second scan of Coder's list; at the walk's level the first scan was the whole of the growth in my probe (a method of statements declaring locals).
