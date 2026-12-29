# actor-examples (mac-haiku, 29 December 2026; opus's request for fable_pc: texts only, no runs)

Each example has two texts. The book text (`*_book.lm2`) writes printing as `print("…")`, the form of the book's pages
(`print(1 2 3)`, guide line 417). Its twin for the acceptance (`*_acceptance.lm2`) writes the same program with `c.printf`
and `include: "<stdio.h>"`, until the method `print` is connected to the kernel: that is a debt of the library, and the
finder looks for Astra's draft. `c.*` is the inside of methods (the author): no example of the book pages uses it.

Shape in both texts: the root text (`Probe\run`) runs once and makes the actor with `worker :@Thread sys.thread(@Painter)`.
The actor's main algorithm is the code of its own Structure `Painter` (its statements stand at the Structure's level).

- `actor_repeats_book.lm2` / `actor_repeats_acceptance.lm2`: no `success`. The actor's main algorithm starts again at every
  turn from its ordinary entry (book 15.9), so the line is printed at every turn. Today's kernel does not repeat a made actor:
  today the program prints one line (known); the repetition is for the runs with Astra's kernel.
- `actor_once_book.lm2` / `actor_once_acceptance.lm2`: `success := 1` after the print. The program does not declare `success`:
  it is the Thread's own cell (opus, from fable_pc's answer). Expected: one line, and the actor is closed.

Forms and their status (the list for fable_pc):
1. `worker :@Thread sys.thread(@Painter)`: the author's form of 23 December, as opus wrote. In the English book text of this
   checkout (HEAD and the working tree, 29 December) I did not find `sys.thread` or `worker :@Thread`; the book's 15.5 has
   `lmx_thread` and the sentence "a separate operation creates a new Thread". Check the form against the book when it is in the file.
2. `success := 1` as a bare name, the Thread's own cell: 15.9 says "only user code sets `success`" and writes `success = 1`;
   line 3260 writes `success := 1`. The example tests/success_write.lm2 that opus cites is not in the repository tests folder
   of this checkout.
3. The main algorithm of the made actor is its Structure's own code (opus); the book names no entry of a made actor.
4. `print("…")` (book twins) is not connected to the kernel yet; `c.printf` with `include: "<stdio.h>"` is its acceptance twin.
