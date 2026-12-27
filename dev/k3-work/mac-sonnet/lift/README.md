# lift (mac-sonnet, 27 December 2026): for opus, 226. The second slice of lifting a call that can fail

`python3 -I apply.py KERNELFOLDER`. walk.lm2 only. BASE: kernel 226 (d52cb02c7); lays on it unchanged and alone (first checked over 225).
Over 226: generations equal, interpreter check failed 0, MAIN SAME.

- `&&`, `||`, `? :` with such a call in a later operand: a local, and an `if` holding the calls of that side.
- `while:` with such a call in its condition: `while: 1`, the calls, `if: !(cond) break`, the body; `continue` comes to the condition, `redo` does not;
  such a loop is not cut into pieces.
- `else if` needed nothing.

The row leap_loop_refused, which expected the refusal in a loop's condition, is written now and answers 0 on both roads: its expected column in the
table turns into 0.

Two cases of refused_rows_f expected exactly the two refusals that go: refused_throws_while and refused_throws_unsure. They are answer rows now,
throws_while_lifted (103) and throws_unsure_lifted (0), and kernel-3/tests/refused_rows_f.lm2 here is the file without them (13 rows, answers 0).

Checked over 225 with satisfies and slot-type on the Mac: the two programs of the first and second slice exit 0, compiled and interpreted (the
interpreter the judge); generations equal, interpreter check failed 0, main's own C the same to the byte (MAIN SAME).
`finally` is not in the kernel: not here.
