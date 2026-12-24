# `decimal` in the interpreter (texts, 24 December 2026; over 13b95c3a3)

`kernel/interpreter_numbers.lm2`, and nine small places of interpreter.lm2 that ask it (`apply.py KERNELFOLDER`); layout and unit have one place each.

- **The TYPE chooses the branch**: `arena_type_to_ref_char module` gives the module of the library whose methods are the operations of a TYPE, «Decimal» for `decimal`, 0 where they are C's. `bigint` is one line more there, and its names for the signs.
- **The library's methods are C behind the door**, which the interpreter cannot walk. It calls their ready C by the row of the path (`Decimal\left_right_to_decimal\add`), found in the tables of the program and not in a graph: so a made Thread, whose graph is a copy of one Structure, computes too.
- **They stand in the program where the program writes the TYPE** and its recipe names the package (Unit, before the code of the root: `state_root_to_int reached`). A program that writes no `decimal` has nothing of the library, as before. With no package a use is refused in the translator's words.
- **A value is its cell**, 16 bytes in the StaticValue (floating 3): what is written into the place later does not reach a value that was read.
- **What goes in**: a decimal, an `int`, a number as written by its exact value. **What does not**, in words: a double; a decimal into an int place; `if: d`, `d && x`; a sign that the library has not (`%`).
- A field with no value holds no cell to write (html/LMX_semantics 15.15.3), for `int` as for `decimal`. A field with a value, `sum :decimal 0.0`, stands in the graph as a declaration and the translator refuses its use too: mac-numbers has it.

Cases: programs/interpreter_decimal (0.1 three times is 0.3; a digit for each group, 31111), interpreter_decimal_refused, interpreter_decimal_no_package.
PROVED: 4068b8054, 218 of 218 over 13b95c3a3, macOS only.
Not yet: a text of a decimal. mac-numbers writes it in the kernel, beside the encoding of the cell from the spelling (opus), and the interpreter and the door print by it; until then the door refuses such a value by name (door.lm2, after 4068b8054). An Array of decimals in the interpreter: not tried.
