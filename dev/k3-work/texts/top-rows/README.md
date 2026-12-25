# The row of a method that stands in a Structure of the top level itself (25 December 2026, over 206, c9e72137e)

A program of generation 2 or 3 prints a row of machine code for each of its methods, and at a start each row is bound to its method by its path. The path of a method that stands in the module itself says the name twice, `Done\Done\go`, as its C name does; the binding looked for a second `Done` inside the first and found none. So such a method had no machine code for the interpreter: its address was refused («the running program holds no machine code of a method whose address is taken»), and its calls were interpreted and not made. The kernel has no method that stands so, so no check of its own showed it. Found by at_group_input (examples).

`apply.py KERNELFOLDER`, native_rows.lm2, one place: where the path reaches nothing and says the name twice, the method is looked for in the module itself. A group of the same name inside keeps its own row, being looked for first.

Test top_level_rows (4 before, 0 after; it wants the short way of the acceptance, else the program has no table of its own and it says 0). at_group_input by the second count: 0, was refused.

PROOF (RP6, macOS, 25 December, over c9e72137e): generations equal, C 3a5ecd438748ced0; the C of main by the two tools the same byte for byte; 139 cases asked, by the short way, 139 passed (interpreter_*, native_rows*, os_native_rows, sys_*, post_*, threads, catch_*, throws_*, running, walk_check, pair, lexer, physical).

NOT TO BE LAID WITHOUT ../handed: with these rows alone a method of the top level that is handed to the interpreter goes to its machine code (c_type_place, red on Linux, 25 December). The two together: RP12, 169 of 169.
