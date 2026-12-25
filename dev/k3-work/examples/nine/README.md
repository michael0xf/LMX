# Interpreter rows of mac-opus's second count (examples, 25 December 2026)

Each folder: `apply.py KERNELFOLDER` (interpreter.lm2), over fd4d6a9c3, order free.

- `block-auto-type`: `T :lmx` with `T: a b c` declares inputs; e070, p_g042_call, type_block_of_structure give 0.
- `group-pointer`: `S :@ (…)` is a pointer to the written group; group_pointer, group_occurrence, e109 (p_e109_alone) give 0.
- `lexical-deep`: `\d\v`, a leading backslash over a path, read and written; lexical_path gives 0.
- `case/`: `interpreter_forms.lm2` and its row ask the interpreter itself for the forms of the three parts (0 with them; on main without them the first check fails).

Open of the nine: type_array_element and type_array_formal (`[]int:` whose name is a word of a TYPE of C: the head stands composed, its TYPE is not told), array_links_copy (a Structure named in a list of links), square_forms (`@[]@:`, given to mac with e102).

Check an interpreter part by a tool that built itself from the patched sources (two steps), then the SHORT way: the short way takes the interpreter of the tool.

macOS, over fd4d6a9c3, such a tool: interpreter_forms, interpreter_check, interpreter_groups, interpreter_context_type, interpreter_path, interpreter_method, rows_interpreted and context_input give 0; Linux not run.
