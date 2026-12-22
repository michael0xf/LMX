# Oracle table, helper, 22 December 2026 (state on main d7480280e)

The oracle: ORACLE-PATHS (36) and ORACLE-OPERATIONS (162) as committed on d7480280e; 198 records. The candidate reference and list shared with this table are
d7480280e rebased by record: the 120 oracle texts that agree, and the 30 own-case expectations of the 53 skipped records (all 30 agree), moved; the list without them.
The check on that candidate (run m64): PASS, wrong 0. Run m63 printed both graphs of every record that does not match the reference as merged.

## Summary of the 198 records

- agree, moved into the candidate reference and off the list: 120;
- open place, judged by the code and the place (`REFUSED 207 ?:?` and `REFUSED ? ?:?`): 15 — the Reader refuses at the dot or the sign the sentence speaks of, so the reference keeps its place `REFUSED 207 l:c` (the check accepts the message after the place);
- do not agree: 22 — below with both graphs; they stay on the list, their reference text unchanged;
- not written yet by the Reader (code 99): 9 — not judged;
- equal or refused as before: 32.

## The records that do not agree, with both graphs

### 270 — tests/parser/current/conditional_missing_colon.lmx — a question with no colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surp

oracle:
```
REFUSED 201 1:11
```
Reader:
```
REFUSED 201 2:1 an expression that the rules of the operations refuse
```

### 272 — tests/parser/current/conditional_missing_else.lmx — an absent second arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus 

oracle:
```
REFUSED 204 1:15
```
Reader:
```
REFUSED 204 2:1 an expression that the rules of the operations refuse
```

### 276 — tests/parser/current/slice_cannot_close_outer_conditional.lmx — the colon inside the square belongs to the square (docs/spec/TERNARY_AND_SLICES.en.md :28, «Nested bounded forms … have their own level»), so the question has no partner. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43

oracle:
```
REFUSED 201 1:9
```
Reader:
```
REFUSED 201 2:1 an expression that the rules of the operations refuse
```

### 277 — tests/parser/current/slice_cannot_close_inner_conditional.lmx — in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): the question inside the square has no colon in its own region (TERNARY :28, «Nested bounded forms … have their own level»). «Unmatched questions, absent arms and surplus delimiters f

oracle:
```
REFUSED 201 1:22
```
Reader:
```
REFUSED 201 1:25 an expression that the rules of the operations refuse
```

### 278 — tests/parser/current/slice_cannot_supply_conditional_else.lmx — in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): the first colon pairs with the question, and the second arm is absent before the next colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects»

oracle:
```
REFUSED 204 1:20
```
Reader:
```
structure fields=1
  frame head="r" body=structure fields=1
    frame head="values[" body=structure fields=2
      frame head="?:" body=structure fields=3
        atom "flag"
        atom "1"
        atom ":"
      atom "6"
```

### 279 — tests/parser/current/slice_double_separator_cannot_close_conditional.lmx — in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): `::` is one sign there, the slice separators, and no single colon is left for the question. D. «Unmatched questions, absent arms and surplus delimiters fail preparation before effect

oracle:
```
REFUSED 201 1:16
```
Reader:
```
REFUSED 201 1:22 an expression that the rules of the operations refuse
```

### 398 — tests/parser/current/assign_token_first_in_group.lmx — an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side; a binary sign takes one operand on each side; the neighbours stay fields of their own (gramma

oracle:
```
structure fields=1
  structure fields=2
    frame head=":=" body=structure fields=2
      PositionalSkip atom ""
      atom "a"
    atom "b"
```
Reader:
```
REFUSED 207 1:2 an expression that the rules of the operations refuse
```

### 399 — tests/parser/current/assign_token_bare.lmx — an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side

oracle:
```
structure fields=1
  frame head=":=" body=structure fields=2
    PositionalSkip atom ""
    atom "a"
```
Reader:
```
REFUSED 207 1:1 an expression that the rules of the operations refuse
```

### 415 — tests/parser/current/assign_colon_space_equal_refused.lmx — a colon with a space before it has no head and is an atom (grammar :1006); `=` is the comparison of the atom and the call. The record's name says refused; no sentence does

oracle:
```
structure fields=2
  structure fields=3
    atom "a"
    atom "b"
    atom "c"
  frame head="=" body=structure fields=2
    atom ":"
    frame head="f" body=structure fields=0
```
Reader:
```
REFUSED 205 1:9 an expression that the rules of the operations refuse
```

### 740 — tests/parser/current/spacing3_signstart_1.lmx — an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left

oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="+" body=structure fields=2
      PositionalSkip atom ""
      atom "a"
```
Reader:
```
REFUSED 207 2:5 an expression that the rules of the operations refuse
```

### 742 — tests/parser/current/spacing3_signstart_3.lmx — an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left

oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="+" body=structure fields=2
      PositionalSkip atom ""
      atom "a"
```
Reader:
```
REFUSED 207 2:3 an expression that the rules of the operations refuse
```

### 743 — tests/parser/current/spacing3_signstart_4.lmx — an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left

oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="+" body=structure fields=2
      PositionalSkip atom ""
      atom "a"
```
Reader:
```
REFUSED 207 2:2 an expression that the rules of the operations refuse
```

### 748 — tests/parser/current/spacing3_signalone_1.lmx — the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; not

oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="+" body=structure fields=2
      atom "a"
      PositionalSkip atom ""
```
Reader:
```
REFUSED 34 4:1 an operation waits for its second operand when its bracket or line closes
```

### 749 — tests/parser/current/spacing3_signalone_2.lmx — the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; not

oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="+" body=structure fields=2
      atom "a"
      PositionalSkip atom ""
```
Reader:
```
REFUSED 34 4:1 an operation waits for its second operand when its bracket or line closes
```

### 750 — tests/parser/current/spacing3_signalone_3.lmx — the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; not

oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="+" body=structure fields=2
      atom "a"
      PositionalSkip atom ""
```
Reader:
```
REFUSED 34 4:1 an operation waits for its second operand when its bracket or line closes
```

### 789 — tests/parser/current/spacing5_cond_2.lmx — «In `flag ? a: b` the form `a: b` is now a Frame headed by `a`. The question mark has no partner, so the conditional expression is incomplete» (grammar :781). «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes

oracle:
```
REFUSED 201 1:6
```
Reader:
```
REFUSED 201 2:1 an expression that the rules of the operations refuse
```

### 795 — tests/parser/current/spacing5_sign_2.lmx — a minus with a space after it adjoins nothing, so it is the binary sign (grammar :730) with its left side omitted: «A missing side in operator notation receives `nil` afresh» (semantics :3524). Confirmed by the lead for a sign that has a binary form

oracle:
```
structure fields=1
  frame head="-" body=structure fields=2
    PositionalSkip atom ""
    atom "x"
```
Reader:
```
REFUSED 207 1:1 an expression that the rules of the operations refuse
```

### 947 — tests/parser/current/levels_hand_atoms_sign_deeper.lmx — `1 + 2` is known and folded (docs/spec/CORE.md :355). a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous 

oracle:
```
structure fields=2
  atom "3"
  structure fields=1
    frame head="+" body=structure fields=2
      PositionalSkip atom ""
      atom "3"
```
Reader:
```
REFUSED 207 2:5 an expression that the rules of the operations refuse
```

### 949 — tests/parser/current/levels_hand_compact_sign_deeper.lmx — a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (se

oracle:
```
structure fields=2
  frame head="f" body=structure fields=1
    atom "a"
  structure fields=1
    frame head="+" body=structure fields=2
      PositionalSkip atom ""
      atom "3"
```
Reader:
```
REFUSED 207 2:5 an expression that the rules of the operations refuse
```

### 951 — tests/parser/current/levels_hand_short_sign_deeper.lmx — a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (se

oracle:
```
structure fields=1
  frame head="f" body=structure fields=2
    atom "a"
    structure fields=1
      frame head="+" body=structure fields=2
        PositionalSkip atom ""
        atom "3"
```
Reader:
```
REFUSED 207 2:5 an expression that the rules of the operations refuse
```

### 952 — tests/parser/current/levels_hand_short_semicolon_sign.lmx — a semicolon closes the short form and, as a delimiter, ends the expression (semantics :536, «commas and semicolons follow the grammar rules»); the sign after it has nothing on its left. D. an omitted side of a sign that has a binary form is a skipped position (semantics :3524)

oracle:
```
structure fields=2
  frame head="f" body=structure fields=1
    atom "a"
  frame head="+" body=structure fields=2
    PositionalSkip atom ""
    atom "3"
```
Reader:
```
REFUSED 207 1:7 an expression that the rules of the operations refuse
```

### 1099 — tests/parser/current/levels_colon_sign_semicolon.lmx — as record 952: the semicolon ends the expression. D

oracle:
```
structure fields=2
  frame head=":=" body=structure fields=2
    atom "x"
    frame head="f" body=structure fields=1
      atom "a"
  frame head="-" body=structure fields=2
    PositionalSkip atom ""
    atom "y"
```
Reader:
```
REFUSED 207 1:12 an expression that the rules of the operations refuse
```

## The open-place records (agree by the rule; the reference keeps its place)

- 341 depth_short_plus_refused.lmx: reference `REFUSED 207 1:3`
- 342 depth_short_power_refused.lmx: reference `REFUSED 207 1:3`
- 343 depth_short_power_assign_refused.lmx: reference `REFUSED 207 1:3`
- 344 depth_short_double_colon_refused.lmx: reference `REFUSED 207 1:3`
- 347 depth_short_equal_refused.lmx: reference `REFUSED 207 1:3`
- 348 depth_short_equal_glued_refused.lmx: reference `REFUSED 207 1:2`
- 349 depth_short_square_group_refused.lmx: reference `REFUSED 207 1:9`
- 353 depth_joined_double_colon_refused.lmx: reference `REFUSED 207 1:5`
- 354 depth_joined_group_refused.lmx: reference `REFUSED 207 1:9`
- 466 foreign_empty_space_dot_c.lmx: reference `REFUSED 207 1:7`
- 467 foreign_empty_space_dot_py.lmx: reference `REFUSED 207 1:8`
- 480 foreign_empty_space_dot_py.lmx: reference `REFUSED 207 1:8`
- 751 spacing4_dotsign_1.lmx: reference `REFUSED 207 1:3`
- 753 spacing4_dotsign_3.lmx: reference `REFUSED 207 1:4`
- 754 spacing4_dotsign_4.lmx: reference `REFUSED 207 1:3`
