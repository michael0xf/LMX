# The address of a place that holds nothing (24 December 2026)

Over 72a6c2f31 (201) after ../number and ../context: `apply.py KERNELFOLDER`, interpreter.lm2.

`b :int` with no value, then `f(@b)`, then a read of `b`: the interpreter refused the address itself with "a read of a place that holds no value". Taking an address reads nothing. Now it may be taken, and from then on the place is not known to be empty: whoever has the address may write there, machine code too.

A place whose address nobody took is refused as it was; a loop that reaches the declaration again makes the place empty again. What is given up: a read after the address was taken and nothing was written is no longer refused; it gives 0, where the compiled program gives what the memory holds.

Test interpreter_lent, five cases (the kernel before: 1). Found by haiku's count: unset_then_written, translate_asked, refused_rows_a to g, sljit_int and others stop there first.
