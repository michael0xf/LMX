# bare-deref: the interpreter road died on `p@` of a bare `@` (signal 11)

Apply: `python3 -I dev/k3-work/examples/bare-deref/apply.py KERNELFOLDER` (interpreter.lm2 only; independent of bare-array). The interpreter now says by words that it cannot tell what lies behind the pointer.
The right answer (3, as compiled) is for 228: on this road the bare `@` of an Array holds its bytes, not its record.
