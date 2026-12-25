# `context: x :T` in the interpreter (25 December 2026, over 206, c9e72137e)

LMX_semantics 17.3.5: «In `context: x :T`, an earlier `lmx` value `T` supplies it. The same requirement applies to an explicit argument and a value from the caller. The modifier alone supplies no type.»

Before: a TYPE named inside a `context:` block was not known as one that comes with its input, so the place was refused with 15, «a place of this TYPE is not interpreted yet».

`apply.py KERNELFOLDER` (interpreter.lm2, seven places, by words):
- `is_type` sees the declarations inside `context:`, `const:`, `required:` too;
- an input of a coming TYPE that the call leaves out takes the value and the TYPE of the caller's place, by the search that `context: x :int` uses; none there: refused, «an input whose TYPE comes with its value is given none»;
- `return: T` has the TYPE that came, wherever the line stands in the DATA; so a method with `value :T` and `return: T` is interpreted too.

Test interpreter_context_type, 12 cases; the answers 2109 (a place filled from the caller is its own) and 8 (`sizeof(T)`, T being a variable) were asked of the compiled program first.

Compiled, 206 refuses honestly a TYPE from a caller's `char` («the TYPE of this actual as a value T»); the interpreter takes it.

Left apart: at_group_input. The method `go` has no row in the program at all, so its address is refused by the interpreter: which methods the translator gives a row.

PROOF (RP5, macOS, 25 December, over c9e72137e): generations equal, C f1d03780413bb273; the C and the text of main by the two tools the same byte for byte; 136 cases asked, 136 passed.

It lies, by words, after interp-method and no-value, and before top-rows and slot-view; built together, the four tests of these give 0.
