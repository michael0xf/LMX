# Forms the former parser reads and the Reader does not read alike (parser_set on main; 22 December 2026)

| parser_set exit | source | the Reader |
| --- | --- | --- |
| 42 | `.(d)f: a` | REFUSED 99 1:1 form not written yet: a depth dot before what is no operation or call |
| 43 | `.(1)[i]` | REFUSED 99 1:1 form not written yet: a depth dot before what is no operation or call |
| 49 | `x: a[-i:]` | read as another tree |
| 51 | `x: 1(y)` | REFUSED 99 1:5 form not written yet: a bracket glued to what is no word |
| 53 | `a .(0): f()` | REFUSED 99 1:3 form not written yet: a depth dot before what is no operation or call |
| 56 | `A [*: ()] B` | REFUSED 207 1:4 an expression that the rules of the operations refuse |
| 57 | `A [*: -> 1 0] B` | REFUSED 207 1:4 an expression that the rules of the operations refuse |
| 58 | `x: [*: 1:0, 2:1]` | REFUSED 207 1:5 an expression that the rules of the operations refuse |
| 59 | `A [+: 1:0; reduce := min] B` | read as another tree |
| 60 | `x: [*(1:0)]` | REFUSED 207 1:5 an expression that the rules of the operations refuse |
| 62 | `x: ёж$a+1` | REFUSED 207 1:10 an expression that the rules of the operations refuse |
| 68 | `x: "a { p; q } b"` | read as another tree |
