# field-call: a method called through a field that holds its address (mac-opus / texts, begun 25 December 2026)

The contract: `dev/k3-actors/fable/CALL-THROUGH-A-FIELD-20261225.md`. For kernel 220 or 221, by `apply.py` (219 changes walk.lm2). No patch yet: this page holds what 218 (05ae3c39d2) answers, by the tool that kernel 216's own tool made of it.

| Row | Due | 218 compiled | 218 interpreted |
| --- | --- | --- | --- |
| field_call_direct `Box\handler(3 4)` | 34 | 15, «A call of a method reached through a path is not written yet.» | refused |
| field_call_named `Box\handler(b := 3 a := 4)`, the field `:@S` | 43 | the same | refused |
| field_call_copied `h :@S Box\handler`, `h(3 4)` | 34 | 15, «the field is a declaration that is not one record» | right |
| field_call_pointer `p :@Box @Box`, `p\handler(3 4)` | 34 | 15, «a local that points to a Structure of the source» | refused |
| field_call_changed, stored and called again | 99 | 15, as direct | refused: the store too |
| field_call_number, a field `:int` called | refused by the rule: «the name is no method and no place that holds one» | 15, as direct | not asked |
| field_call_author, html/operators/math.en.md:34-60 | 31 | 15, as direct | not asked |

`h :@S @(Box\addition\add)`, `h(3 4)` gives 34 compiled already: a call through a VARIABLE of a signature is written. What is missing is the PLACE: a field declared with the address of a method stays a declaration, not a record, so it can be neither read, nor stored into, nor called.

Order of the work: (1) the place is read; (2) it is stored into; (3) the call by path, `:@S` and bare `@` with a written method; (4) through a pointer; (5) the interpreter's same four; (6) the words of what stays refused. Still to be written as rows: an input left out while the holder has a field of the same name, `f :@ 0`, two instances, merge with the target outside and inside. Open, not guessed: named actuals through a bare `@`.
