# The list of failures of an operation (fable_pc, THROWS-LISTS-OF-OPERATIONS-20261226; plan item 40)

- `apply_group.py` (over 223): an Array declared from a value in parentheses is refused by words (before: zeros and 0, a silent wrong answer; `ACCEPTANCE-ROWS-GROUP.tsv`).
- `apply_1.py` (part 1, over 223): a call from the root asks for the callee's list before it refuses (empty: an ordinary call); the list of an operator of the table of operations is empty. Verified: generations 2 and 3 equal, 55 of 55 throw and array rows, the two probes of `ACCEPTANCE-ROWS.tsv` (7, 42; both roads). Lays with `apply_group.py`: without it `p :[2][2]int (a [*] b)` in a book program answers 0.
- What part 1 does not free: s0710 waits for the operators over whole Arrays; s0785, s1976, s1746 declare failures of their own (part 3).
