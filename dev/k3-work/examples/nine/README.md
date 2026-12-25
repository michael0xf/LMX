# Interpreter rows of mac-opus's second count (examples, 25 December 2026)

Each folder: `apply.py KERNELFOLDER` (interpreter.lm2), over fd4d6a9c3, order free.

- `block-auto-type`: `T :lmx` with `T: a b c` declares inputs; e070, p_g042_call, type_block_of_structure give 0.
- `group-pointer`: `S :@ (…)` is a pointer to the written group; group_pointer, group_occurrence, e109 (p_e109_alone) give 0.

Run a row only the LONG way: `LMX_CASE_WAY=short`, as `build/texts/run208.sh` sets it, takes the interpreter of the TOOL, not of the patched sources, and every patch looks like no patch. The translation then takes more than 60 s: give it 600.

macOS, tool of 212 over the sources of 215: neighbours `interpreter_context_type` and `interpreter_groups` end by 139 and `interpreter_check` is refused, the same with and without these patches; not run on Linux, nor with a tool of 215.
