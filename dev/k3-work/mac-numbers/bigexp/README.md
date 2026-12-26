# `**` with an exponent past int (opus's rule, asked through mac-haiku, 26 December): measured over 221, nothing to mend at the two casts

The casts of `right\magnitude` to int (kernel/interpreter_numbers.lm2, in `powered` and before the call of a library of numbers) never get a value past int:

- a WRITTEN exponent past int (`x ** 4294967296`, `x ** 3000000000`) is refused at translation: «a power with an exponent that is no int» (probe p1, p2 of this note);
- an exponent of a wider TYPE (`long`, `size_t`) is refused at translation by the same words (p3, q8);
- an `int` exponent cannot be past int: `n * n` of n = 65536 is the int 0 already, in the interpreter as in the compiled C (q7: `y :int n * n` gives 0), so `x ** (n * n)` is `x ** 0` = 1.

So the only thing that runs past int is int arithmetic itself, as anywhere in C; whether the interpreter is to fail on an int overflow is a question of all int arithmetic, not of `**`.
The probes are in probe/.
