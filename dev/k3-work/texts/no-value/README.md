# A call that gives no value, in the interpreter (25 December 2026, over 205, b7561ab83)

LMX_semantics, the description of a result: «Each activation obtains its own result when `return: value` executes in CODE. Bare return exits without a value; ordinary completion of the body likewise leaves the call without a return value.»

Before: a method of a group with `return: int` that reached the end of its body was refused with 15, «a method that ends without return: is not interpreted yet», and so was a bare `return` in it. And a call that gives no value (of a procedure too, so it stands in 205) was taken in silence for 0 in `if:`, in `&&` and `||`, and in some declarations.

`apply.py KERNELFOLDER [TESTSFOLDER]` (by words; interpreter.lm2 9 places, interpreter_numbers.lm2 1, interpreter_check.lm2 2):
- the end of the body and a bare `return` leave the call without a value, whatever the group describes;
- a call within an expression goes by `called_for_value`, one place, which refuses its absence by words, «a call that gives no value is used as a value»; a call that is a statement goes as before.

Tests: interpreter_no_value, 17 cases (five go, twelve refused); context_forward (sonnet's) gives 0 by the interpreter with this. end_without_value is refused at its last line, `held :@Model Held\falls()`: a use of the value that is not there; the compiled program reads what C leaves there. The refusal is the rule's.

PROOF (RP4, macOS, 25 December, over b7561ab83): generations equal, C 0e7c08733634d587; the C and the text of main by the two tools the same byte for byte; 137 cases asked, 137 passed (interpreter_*, sys_*, graph_*, post_*, threads, throws_*, catch_*, context_*, walk_check, pair, lexer, physical). The translator is not touched.

It lies, by words, after interp-groups, computed-step, forest, interp-whole and interp-fill; the four tests of these together give 0.
