# iterate-native (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 216 (db1799ad2a): `interpreter.lm2` only, one place.

**Cause of the SIGBUS of `iterate_book`** (mac-haiku's `../../mac-haiku/iterate-segfault` found where): the interpreter called the machine
method `cycles\iterate` by its row and put into its input `iteration` the interpreter's own entry of the handed code. The machine method reads
there a closure and calls its first word: it is data.
**Change**: where an input of a native call holds code handed by the interpreter, the row is not called and the method is interpreted. It is
asked by what the input holds, so it covers every machine method that gets handed code in an input of its own; code put inside a Structure or
an Array that a machine method takes is not covered. The other way opus named, giving the machine method an entry it can call, is not made.

**Row**: `ACCEPTANCE-ROWS.tsv`, `kernel-3/tests/own_iterate_book.lm2` (the count's wrapper of `iterate_book`, its exit 0 only where the
interpreter gives 0).

**Proven on macOS over 216, together with `../second-count-3`**: generations equal, interpreter_check 0 failed, MAIN SAME, 38 of 38 cases
of the build's checks, 119 of 119 refused_* and interpreter_* rows, 180 rows of the own count without a wrong value, the four `iterate_*`
rows of the count 0. The row `own_iterate_book` exit 0 (built the long way). 216 still needs the change: by 216's own tool `iterate_book`
dies with SIGBUS. **Not run**: Linux.
