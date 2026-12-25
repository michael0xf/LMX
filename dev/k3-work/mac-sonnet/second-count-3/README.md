# second-count-3 (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 215 (fd4d6a9c3): `interpreter.lm2`, `unit.lm2`, `walk.lm2`.

## What it does
Rows of the second count that now give their value by the interpreter: `call_result` (a block `T: a b c`; `third :int` from a floating value),
`type_of_name` (`type(x)` as the TYPE of an input), `lmx_places` (`@@` takes a pointer to a pointer of any TYPE), `sys_priority`
(`sys.priority` calls the method inside its group, the arena written for it).
Translator words: `h :Holder` as an input names the rule; `return: int` in CODE says «a return of a TYPE word is no value».
Not yet: `call_result_more` (`p :@T`), `c_type_result` (a result of a C struct TYPE).

## Proven, on macOS over 215
The full proof: generations equal, interpreter_check 0 failed, MAIN SAME, 38 of 38 cases of the build's checks, 118 of 118 refused_* and
interpreter_* rows (with root_place_formal), 180 rows of the own count without a wrong value.

**After that proof one place changed**: how `body()` recognises a block `T: a b` (names alone, not a statement's word, then a cheap search for
`T :lmx`; before, the whole marker search ran on every call written `f: a b`, and it is long). Checked after the change: `call_result` 0,
`family_types` 0. The generations and the tables were **not** run again (disk and time before the 16:00 stop).

`family_types` and `family_types_control` passed the 20 s of the own count by time, not by value: by 215 itself `family_types` takes about 67 s of
processor on this Mac this evening.

Calls of translating the kernel: main 2305003567, with this share 2301352713.
