# repeated: `(i)name` of a local in the translator (item 28, part 2; examples, 25 December 2026; over db1799ad2)

A local declared more than once is read and written by its number, `(1)a := 9`, `(0)a * 10 + (1)a`; the interpreter did so already. In C the first occurrence keeps its word, the k-th later one is `lm_<k>_<name>`. A bare `a` where two declarations stand is refused 11 in the words that existed, and so is a number that is not there («the occurrence selects no field of that name»).

- `apply.py KERNELFOLDER`: `walk.lm2` and `layout.lm2`. One lookup answers the occurrence asked (`NameHit asked`); a word `(i)name` gets its TYPE and its text from it; the three writers of a local's name (a record, a declaration cell, a member of a block) put the mark before a later occurrence.
- `lmx-dev/kernel-3/tests/`: six translator programs and `interpreter_repeated_names.lm2` with the same six texts.
- `ACCEPTANCE-ROWS.tsv`: their rows.

Checked on macOS over 216: the C of the unpatched kernel is the same byte for byte except the translator's mark on line 2; generations 2 and 3 are equal. By that tool: the seven new rows, 47 neighbours and the 23 rows of the nine parts (forms of the interpreter, already in 216) pass; `type_from_actual` and `decimal_type_array` with `LMX_LIBRARIES=third_party/lmx_c99_compact/vendor`. Linux not run.

## Part 3: two inputs of one name (`apply_inputs.py`, after `apply.py`)

A group that declares `x` twice has the parameters `x` and `lm_1_x`; the method reads and writes them as `(0)x`, `(1)x`; a call gives them by position or as `(i)x := v`; a bare `x := v` and a bare `x` are refused 11. Both the translator and the interpreter (`(i)x := v` was not interpreted before). `walk.lm2` and `interpreter.lm2`. Rows: `ACCEPTANCE-ROWS-INPUTS.tsv`.

Not written yet: an Array or a name of a TYPE of C among them; the same call through a reference; a repeated local Array, which `array_local` writes (not tried).

Checked on macOS over db1799ad2 with both patches: the C of the unpatched kernel differs only by the mark on line 2; generations 2 and 3 are equal; 73 rows pass with the self-built tool (part 2, part 3, 47 neighbours, the rows of the nine). Linux not run.

## The default (`apply_default.py`, after the two above)

An input of a repeated name that the call leaves out takes what a single input takes: the active frame's own when the method calls itself, else its place of the graph (so `Model\(1)x := 2` before the call is seen). Without the second fix the body's `(1)x` did not count as naming the input and the declared value was given silently. Rows: `ACCEPTANCE-ROWS-DEFAULT.tsv`. With all three patches over db1799ad2 (macOS): the C of the unpatched kernel differs only by the mark, generations 2 and 3 equal, 78 rows pass.

## The owner's repeated place (`apply_owner.py`, over kernel 217 and `apply_default.py`)

A method below the owner reads and writes `(i)x` of the owner: the hidden formals are `lm_x`, `lm_lm_1_x`, a call passes each, and the test whether a method needs a place now looks inside the composite word. The interpreter did it already. Rows: `ACCEPTANCE-ROWS-OWNER.tsv`. Over 217 with the two patches (macOS): the C of the unpatched kernel differs only by the mark, generations 2 and 3 equal, 84 rows pass. Linux not run.
