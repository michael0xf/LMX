# F3 (moveField: a call of what is not one method) and F6 (a path whose Structure is not found): kernel gaps, for mac-numbers (haiku, 30 December 2026)

For mac-numbers: F3 is book_123, 124, 125, 127, 128 (letters); F6 is book_36 (letter and run). Each with the expectation of the book in ROWS.tsv. The letters answer 126 silently with the words of the refusal.

| row | expectation of the book (round two) | refusal words on 233G (run.out) | the book's sentence |
| --- | --- | --- | --- |
| book_123_letter | 76 | a call of a post was not made: a call of what is not one method of the program is not interpreted yet | The `moveField` method moves an existing Structure to a selected element of the destination parent. |
| book_124_letter | 106 | a call of a post was not made: a call of what is not one method of the program is not interpreted yet | It stores the Structure's address in that element, changes its `parent`, and empties its former slot. |
| book_125_letter | 137 | a call of a post was not made: a call of what is not one method of the program is not interpreted yet | The operation combines an element store, `sys.changeParent`, and an occurrence lookup in the former parent. |
| book_127_letter | 142 | a call of a post was not made: a call of what is not one method of the program is not interpreted yet | Deep merge sets new parent links through its shared map. |
| book_128_letter | 88 | a call of a post was not made: a call of what is not one method of the program is not interpreted yet | Changing `parent` and moving a field affect different parts of that representation, so a move updates both consistently. |
| book_36_letter | 26 | a call of a post was not made: a path whose Structure is not found is not interpreted yet | Checking finishes before the entire immutable result is published. |
| book_36_run | 26 | - | book 36 (9.3 — html/LMX_semantics.en.md:1680): Checking finishes before the entire immutable result is published. |
