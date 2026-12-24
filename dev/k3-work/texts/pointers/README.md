# Pointers in the interpreter, and a decimal in the door's answers (24 December 2026)

Over c3282ae20 with ../interpreted (f1dda5735) and mac-sonnet's cad7f1d28 in it: the folder holds whole files. For a kernel that has them already, two scripts lay what is new, by words: `apply_pointers.py KERNELFOLDER` (layout, interpreter), `apply_decimal_text.py KERNELFOLDER` (door).

**Pointers**: `p[i]` (a negative i too), `p + n`, `n + p`, `p - n`, `p - q` (a ptrdiff_t), `p += n`, `p -= n`, `p++`, `p--`, `<` `<=` `>` `>=`, for pointers to system TYPEs and to pointers. `@` with no TYPE has no step and is refused, as before.

**Whose text may follow what** (opus's thought): an address that the arena holds is followed as before. One that it does not hold, memory of `Memory count_size allocate`, is followed only by the program's own text and only as a system TYPE or a pointer. The program's own is a group from which every step up to the top of the graph of the current Thread is a cell of its owner; the document of an agent is given a parent and is no cell of it. It is asked once a call, and only where such an address is met (InterpreterFrame own).

**The door** writes a decimal by the Printer (mac-numbers' `record_text_to_int spelled`); an infinity and what is no number are refused by words. `../door/programs/money.lm2` is a program to ask.

**Tests**: interpreter_pointers (new, its row here); interpreter_check: the two cases that wanted «arithmetic on a pointer is not interpreted yet» give values now; post_ends_turn, post_ends_native: their comments name the true source of the rule. memory, physical, interpreter_inputs are those of ../interpreted.

**Joining**: with mac-numbers' 67ca29701 one conflict, interpreter.lm2 `state_type_to_int pointered`: its `return:` with bigint_cell and my new method `stepping` after it both stay. Laid so on the Mac, the signs of ../numbers/signs are right.

**Not done**: a path through a pointer to a record that no arena holds (`p\field` of a C struct on the heap) is refused: 14 of the 76 cases stop there. A decimal in a letter from the interpreter is not tried.
