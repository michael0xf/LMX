# Forms the former parser reads and the Reader does not read alike (parser_set on main; 22 December 2026)

| parser_set exit | source | the Reader |
| --- | --- | --- |
| 38 | `x: a .(2)+ b` | REFUSED 99 1:6 form not written yet: a depth dot with an operation after its group |
| 39 | `x: a .(2) + b` | REFUSED 99 1:6 form not written yet: a depth dot with an operation after its group |
| 40 | `x: a .(2)+ b, c` | REFUSED 99 1:6 form not written yet: a depth dot with an operation after its group |
| 41 | `.(d)f(a)` | REFUSED 99 1:1 form not written yet: a depth dot with an operation after its group |
| 42 | `.(d)f: a` | REFUSED 99 1:1 form not written yet: a depth dot with an operation after its group |
| 43 | `.(1)[i]` | REFUSED 99 1:1 form not written yet: a depth dot with an operation after its group |
| 49 | `x: a[-i:]` | read as another tree |
| 51 | `x: 1(y)` | REFUSED 99 1:5 form not written yet: a bracket glued to what is no word |
| 52 | `x : y` | REFUSED 205 1:3 an expression that the rules of the operations refuse |
| 53 | `a .(0): f()` | REFUSED 99 1:3 form not written yet: a depth dot with an operation after its group |
| 54 | `f(a, -1:2)` | REFUSED 99 1:7 form not written yet: a number that heads a Frame |
| 56 | `A [*: ()] B` | REFUSED 207 1:4 an expression that the rules of the operations refuse |
| 57 | `A [*: -> 1 0] B` | REFUSED 207 1:4 an expression that the rules of the operations refuse |
| 58 | `x: [*: 1:0, 2:1]` | REFUSED 207 1:5 an expression that the rules of the operations refuse |
| 59 | `A [+: 1:0; reduce := min] B` | read as another tree |
| 60 | `x: [*(1:0)]` | REFUSED 207 1:5 an expression that the rules of the operations refuse |
| 62 | `x: ёж$a+1` | REFUSED 207 1:10 an expression that the rules of the operations refuse |
| 68 | `x: "a { p; q } b"` | read as another tree |
