# second-count-3 (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 215 (fd4d6a9c3): `interpreter.lm2`, `unit.lm2`, `walk.lm2`.

## What it does
Rows of the second count that now give their value by the interpreter: `call_result` (a block `T: a b c`; `third :int` from a floating value),
`type_of_name` (`type(x)` as the TYPE of an input), `lmx_places` (`@@` takes a pointer to a pointer of any TYPE), `sys_priority`
(`sys.priority` calls the method inside its group, the arena written for it).
Translator words: `h :Holder` as an input names the rule; `return: int` in CODE says «a return of a TYPE word is no value».
Not yet: `call_result_more` (`p :@T`), `c_type_result` (a result of a C struct TYPE).

## What was proven, and what was not (macOS, over 215)
1. **The full proof, with an earlier test in `body()`**: generations equal, interpreter_check 0 failed, MAIN SAME, 38 of 38 cases of the
   build's checks, 118 of 118 refused_* and interpreter_* rows (with root_place_formal), 180 rows of the own count without a wrong value.
2. **`body()` was changed after it.** The earlier test ran the whole search for the marker on every call written `f: a b`, and that search is
   long: `family_types` passed the 20 s of the count. Now it first asks cheaply whether the group holds a declaration of that name.
3. **The final file, by the long way** (the kernel compiled from the patched sources with the case), with `../iterate-native` laid too, all as
   their rows expect: call_result, family_types (25 s with its translation), family_types_control, type_of_name, sys_priority, lmx_places,
   iterate_book, iterate_named, iterate_square, iterate_twice, piece_call, double_control, double_family, array_input, end_without_value,
   returned_value. **Generations, the refusals and the whole count were not run on the final file.** Prove it again over 216.

A case of the count built the short way takes the interpreter from the tool, not from the folder's files. Two of my checks after the change
were of that kind and checked nothing, and what I said from them, that 215 itself takes 67 s on `family_types`, was wrong: what was measured
was this share's earlier `body()`.

Calls of translating the kernel, with the earlier `body()`: main 2305003567, with this share 2301352713.
