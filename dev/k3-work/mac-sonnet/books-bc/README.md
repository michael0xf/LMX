# books-bc (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 218 (05ae3c39d2); lies over `../book-finds` and `../bigint-view` too. Six silent faults of the
books' check, parts B, C and s0254, listed at the head of `apply.py`. Row: `ACCEPTANCE-ROWS.tsv`, `kernel-3/tests/interpreter_books.lm2`.
**Not proven yet.**

Not here: s1785/01b (a failure of `throws: copy(@X)` that nobody takes: the interpreter has no check at the call), the `const` write (both
roads), the four forms of the scripts.

Met on the way, clean 218: `value :int a[0][1]` is refused «a call of what is not one method of the program is not interpreted yet»;
`value := a[0][1]` and `return: a[0][1]` work.
