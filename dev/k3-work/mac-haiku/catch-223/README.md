# Catch of the implicit failures on the interpreter (kernel 223, b194e2387), mac-haiku

- `apply_raise.py` — the one place (LMX_semantics :1849–1852): an operation refusal becomes the implicit failure `interpreter`
  where the book has it (a null dereference, an integer division or remainder by the integer zero); the words of the rule travel
  with the failure and an uncaught failure ends the method with them. Its anchors are counted; it changes nothing else.
- `twins/` — the five probe programs of cloud-fable-3 as interpreter twins (the program, then the RuleDriver of its rows.sh).
- `ROWS-interpreter.tsv` — the acceptance rows for the interpreter road only.

Why the translator's road has no rows for 01b and 01c (one line, as mac-opus asked): native L2 makes no check at each element
of an Array or at each division, and the book leaves that to the caller (LMX_semantics :1528 and :3632), so nothing is caught
where nobody asks; those two programs are written for the interpreter alone.
