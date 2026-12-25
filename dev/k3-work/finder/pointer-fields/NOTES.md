# Pointer declarations: store or read (fifth's request; main HEAD; read only)

- Cases on main: holder_field, pointer_field, pointer_field_initial, pointer_field_zero are in lmx-dev/kernel-3/tests; thread_names is in lmx-dev/kernel-3/programs (the acceptance row gives the program path); start_by_path is not a file: tools/lmx_dev/acceptance_cases.tsv:228 names it as the case of holder_field.lm2 (entry HolderField\run). Its content is holder_field.lm2.
- Access kinds: DECL = the declaration as written (value 0, a value, or none); STORE = a line that writes the place with `:=`; READ = a line that only reads it; DECL (initial value) = a declaration whose value reads another place; CALL-BIND = a call that binds an actual to a formal (no line of its own).
- Writes through a pointer (p\n := 8, r\m := 9) change the Model field, not the pointer; they are listed as STORE into Model, not into the pointer.
- The table is by reading the source at main; the programs were not run.
