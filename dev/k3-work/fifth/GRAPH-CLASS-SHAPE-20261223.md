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

## fable_pc's two questions (by reading)

**Can a text produce the cell of a refusal?** The builder's plain walk of a text is meant (no template walk).

| refusal | a text produces it? |
| --- | --- |
| name | no: a name is a spelling or a Structure |
| type (template, requirements, rank) | no: such a row is made only where a counter is a word, on the walk that has a marker (`builder.lm2` :260-270, `if: marker = 0` returns) |
| parent, wide, pointer | no: the builder sets parents to Structures, records have their TYPE's bytes, a text writes a pointer as a number and the builder's pointers aim at records or Array storage |
| empty | none found: an empty place (`a,,c`) is an absent record, not 0 |
| array | no by reading: the builder makes Array records of system TYPEs only, so no `Array` of Structures stands in a built graph; arrays of arrays of int are written (the proof) |
| value | none found: the families a text makes are written (measured by the proof, 09:06: bool, int of several TYPEs and bases, floats, long double, char, strings, a wide string) |
| target | no: a pointer to a Structure of the source is handled by trying the targets first |

**Where the text road binds a method's native entry:** nowhere for a program's methods: they call each other by their C names. The only bindings are the three services
putting their own Thread's body: `deliver.lm2:237`, `interpreter.lm2:1603`, `parser_service.lm2:42` (`Calls arena_graph_body put`). So there is one place for each, on
either road.

**The proof case is written and passes** (`graph_copy_bytes`, the row word `two:`): a text of scalars of seven TYPEs, strings, a pointer to a number, nested Arrays and
Structures, a method with CODE, a comment and a list gives the same bytes from the text and from the commands. With bool, hex, octal, a character literal, a wide string, a pointer to a Structure of the source
and a call of literals added, it still passes (09:06).

