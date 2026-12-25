# A step chosen by the TYPE of an element (25 December 2026, over 207, d68226d63; asked by mac-numbers, decimal_case_array)

`half\(choose(type(row[2])))\of(row[2])` was refused by the interpreter, «a call of what is not one method of the program»: the TYPE of an expression was told of a name, a path, a call, a sign, and not of an element by an index. `apply.py KERNELFOLDER`, interpreter.lm2, three places: the TYPE of `name[i]`, `name[i][j]` and of `p[i]` is that of the elements, told without computing the index or the element; and the branch is chosen by the TYPE itself, with no value made up for the question, so that a TYPE that is no system number can choose too.

Test interpreter_element_type, five cases. decimal_case_array itself has not been run by the second count: it wants mac-numbers' library in the harness.

PROOF (RP13, macOS, 25 December, over d68226d63 by the short way, with own-initial, called-reads, not-ready, top-rows and handed laid in this order): generations equal, C c808e812a55462da; the C of main by the two tools the same byte for byte; 164 cases asked, 164 passed.
