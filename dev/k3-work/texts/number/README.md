# The address of a method as a number (24 December 2026)

Over 72a6c2f31 (201): `apply.py KERNELFOLDER`, interpreter.lm2, three places.

In the interpreter `@(G\take)` is the node of the graph. Cast to `@` it has been the machine code of the method since ../bare; made a NUMBER it stayed the node: `(cast: (uintptr_t) @(Memory\address\free))` gave another value than the compiled program, with no refusal.

- a cast to an integer and a store into an integer place: the address of the machine code, or the refusal of ../bare where the running program holds none;
- `@(m) = p` and `@(m) != p` where p is a bare `@`: the machine code is compared;
- `(cast: (bool) x)` of an integer or a pointer is 1 where x is not 0 (it was refused for anything over 1).

Test interpreter_number, eight cases (the kernel before: 1). Found by haiku's count: interpreter_bare, a test of the interpreter run by the interpreter, gave 3; it gives 0 now.
