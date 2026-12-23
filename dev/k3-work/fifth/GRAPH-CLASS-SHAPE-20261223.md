# The class GraphTool writes: its shape, its size, what the tool does not repeat, its proof (fifth, 23 December; by reading `kernel/graph_tool.lm2`, no run)

For fable_pc, and for helper, who samples the translation of the shape.

## Shape

One module, named by the caller (`Imprint`):

- `start`, method `build`: allocates the table of TYPE descriptions (N places), fills it, opens `put` (`GraphPut`, with the count of objects and the deepest stack), holds
  the commands of the FIRST part inline, then calls `part_1\build(put)` … `part_K\build(put)` in order, takes `put\root`, releases.
- one group `part_i` for each further part: `put :@GraphPutState`, `return: int`, method `build` with at most `bound` commands (the tool passes 1000) and `return: 0`.
- `types`, method `fill`: for each TYPE description, its axes (where it has them) and one intern call.

**Flat.** No method per Structure and no nesting in the code: the depth of the graph is a stack inside `put`. So the whole kernel is about commands/1000 methods of
about 1000 one-line statements each, all in one module.

## Where the bytes go

One command is one line: twelve spaces, `GraphPut\<group>\<method>(put …)`, the name of the cell as the last actual. Kinds: a row of words in one command (and a
Structure of words only, in one); an integer value (one group for each of 22 C types); a float by its bytes; a Structure opened by another route (`put_number\enter`);
an Array (`apart`) and each element; pointers (`_address`, or target number and offset).

15 MB for 325,628 cells is about 46 bytes a cell. The fixed part of a line (indentation and `GraphPut\…\…(put `) is most of it: **the size follows the number of
commands, not the data.** The split by kind of command needs a count (one run of the tool's census; not made).

## What the tool refuses (each with the cell)

| refusal | where |
| --- | --- |
| a name that is neither a spelling nor a Structure | :709 |
| a TYPE with a template, requirements or rank; a family that is no system kind; an axis that is no size; a description the kernel does not intern | :533, :536, :539, :554 |
| a parent that is neither 0, the root nor a Structure of the arena | :1665, :1669 |
| a Structure met by another route than a slot with a cell that is 0 | :1827 |
| an Array whose element is neither scalar nor pointer, or has no bytes | :900, :1437 |
| a pointer into the arena that is no record, object or Array storage | :1596, :1611, :1618 |
| a record of a TYPE the tool does not write (a float record not of 4, 8 or 16 bytes; another family) | :1035, :1555 |
| a record whose bytes are not its TYPE's size | :1085 |
| a TYPE that points at what the class cannot make before its TYPEs (tried again with the targets first) | :1915 |

## What it passes over (no refusal; each is a gap against «repeats the graph»)

- **An address outside the arena is written as the number it is** (`resolve` answers -3, :1578-1589). In another process it names nothing.
- **The native entry of a method is not written:** the copy holds the methods' Structures with no function bound (planned on the design page of 20 December, :129; no code).
- With `counts` given (the census) a refused cell is left out and the class is written all the same.
- What is no cell and no name of a cell is not copied: the conversion rows and the Thread's facts.

## The proof

«Built from the text and built from the commands print the same bytes by toLmx»: **no case does that today once the `graph_part` cases go.** `tests/graph_part.lm2` (a
trial, no row of the table) compared printed text. `tests/graph_tool.lm2` makes the two builds and compares them with the tool's own comparer, not by bytes, and is no
row either; the one row, `graph_tool_types`, tests that comparer. A two-build case that prints both by toLmx is to be written.
