# The methods under `os:`, their native rows and the interpreter (24 December 2026)

Over main: `apply.py KERNELFOLDER`, modifiers.lm2, walk.lm2, native_rows.lm2, interpreter.lm2.

- A row says `Platform\ref\create`; in the graph the method stands under `Platform\os\default`. The binding did not open `os`, so no method that depends on the platform had its machine code, and the interpreter read its text.
- The interpreter read `default` always. Now the branch is that of the platform the program was built for (`Target\target\name`), not of the machine that translated.
- One reading of the rule, `Modifiers\arena_os_target_name_to_ref_lmx\branch`: the branch of the target where it has the name, else default. The walk asks it (its own loop is taken out), the binding of the rows asks it, the interpreter asks by the walk.

Test os_native_rows: a method in the branch alone, in default alone, in both, where the branch wins; the branch of another platform gets no row. Without the mend it gives 2.
