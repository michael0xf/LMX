# onepass (speed, 25 December): a name is compared with a word in one pass

`Printer arena_name_word equals`: the letters are compared while the word's length is found, without
`Memory text measure` and `left_right_count compare`. The same answers by construction. `printer.patch`: these lines only.

Over 216, a turn of the interpreter with one store: **2195 calls before, 1979 after**; time per turn unchanged within
the noise (35.3 and 35.1 µs, loaded machine). Generations equal; 306 of 308 cases pass, the other two
(catch_break, sljit_native) were not prepared in my tree for want of the sljit folder.
