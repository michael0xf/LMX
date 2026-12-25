# iterate-native (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 215 (fd4d6a9c3): `interpreter.lm2` only, one place.

**Cause of the SIGBUS of `iterate_book`** (mac-haiku's `../../mac-haiku/iterate-segfault` found where): the interpreter called the machine
method `cycles\iterate` by its row and put into its input `iteration` the interpreter's own entry of the handed code. The machine method reads
there a closure and calls its first word: it is data.
**Change**: where an input of a native call holds code handed by the interpreter, the row is not called and the method is interpreted. It is
asked by what the input holds, so it covers every machine method that gets handed code in an input of its own; code put inside a Structure or
an Array that a machine method takes is not covered. The other way opus named, giving the machine method an entry it can call, is not made.

**Row**: `ACCEPTANCE-ROWS.tsv`, `kernel-3/tests/own_iterate_book.lm2` (the count's wrapper of `iterate_book`, its exit 0 only where the
interpreter gives 0).

**Proven on macOS by the long way only** (the kernel compiled from the patched sources with the case): the row exit 0 (without the change the
program dies with SIGBUS), iterate_book and iterate_named 0 with this change alone; with `../second-count-3` laid too, iterate_book,
iterate_named, iterate_square, iterate_twice, piece_call 0. **Not run**: generations, the tables, Linux.
