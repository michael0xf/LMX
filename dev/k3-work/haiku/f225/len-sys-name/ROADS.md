# ROADS: len_sys_name (base kernel 222, commit 80b4601155)

Program: `scratchpad/f225/programs/len_sys_name.lm2`, entry `Probe\run`. `F\len(sys.name(foo))` is 3, so the value is 3 - 3 = 0 on both roads. Not run (no tool, generation or acceptance was run).

## Translator road (expected after apply: compiles and runs, product exit 0)

- Before (letter 14:37): the C writes the call as `F_len_("foo")`, and the product segfaults (TinyCC and gcc).
- Rules: `html/LMX_semantics.en.md:2418` (sys.name returns the token bytes in an ordinary variable-length `[]char`, no trailing NUL: length 3); `:2420-2424` (the table: `x` gives `78`); `:2426` ("The result is one Array actual in both `f(sys.name(foo))` and `f(a := sys.name(foo))`; its characters do not expand into actuals"). Line 2426 also says the operation does not promise a fresh allocation, so a local copy is allowed.
- Cause: `walk.lm2` `bind_write` (base 24791-24802) sets `had_array` for a `sys.name(word)` frame, because its TYPE is `characters`. That skips the literal route `state_slot_literal_to_int\actual` (base 27319-27361), and `node` writes the frame as `"foo"` (base 22344-22359).
- Change (`apply.py`, three anchored blocks in `walk.lm2`): the frame counts as a written literal in `array_local` (base 7517), is not a named Array in `bind_write` (base 24793), and is accepted as a source by `state_slot_literal_to_int\actual` (base 27360). The actual becomes `lm_vN`, a local `[]char` copied from `"foo"` before the statement (copy at base 7997-8004). The call becomes `F_len_(lm_vN)`, and the product returns 0.

## Interpreter road (expected: 0, unchanged)

- The answer 0 is right: 3 - 3. The sys.name branch is `interpreter.lm2:5281-5282`. The change touches only walk.lm2 writer functions, which the interpreter does not call.
