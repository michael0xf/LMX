# Oracle table, helper, 22 December 2026

Main 3f2bc42e7 (kernel and references as on that commit). The oracle: ORACLE-PATHS (36) and ORACLE-OPERATIONS (162), 198 records in all, put in by number
into the reference; the list of not-compared records as on main. `reader_check` with both graphs printed for each record that does not match.
Run: m58 (the tree is `git archive 3f2bc42e7` with the three files; PASS, the list and the sums hold).

Agreement is the reference rule: the oracle text equals the Reader text. A refusal with an open place (`REFUSED 207 ?:?`, `REFUSED ? ?:?`) is judged by the
code, and the place the Reader gives is shown with the character that stands there in the source; the place is right when it is the sign the sentence speaks of.

## Summary of the 198 records

- agree and leave the list: 116 (their oracle text goes into the candidate reference, see the candidate share);
- do not agree: 26 (below, with both graphs; the reference keeps its text for them and they stay on the list);
- the reader does not write them yet (code 99): 34 (not judged; the reference keeps its text);
- equal or refused as expected already: 22.

| record | path | agrees | group | the Reader gives |
|---|---|---|---|---|
| 245 | t233_g04_address_compact.lmx | no | D | structure fields=1 |
| 270 | conditional_missing_colon.lmx | no | B | REFUSED 201 2:1 an expression that the rules of the operations refuse |
| 271 | conditional_missing_then.lmx | no | B | REFUSED 203 1:13 an expression that the rules of the operations refuse |
| 272 | conditional_missing_else.lmx | no | B | REFUSED 204 2:1 an expression that the rules of the operations refuse |
| 273 | slice_fields.lmx | no | D | structure fields=13 |
| 276 | slice_cannot_close_outer_conditional.lmx | no | B | REFUSED 201 2:1 an expression that the rules of the operations refuse |
| 277 | slice_cannot_close_inner_conditional.lmx | no | B | REFUSED 201 1:25 an expression that the rules of the operations refuse |
| 278 | slice_cannot_supply_conditional_else.lmx | no | C | structure fields=1 |
| 279 | slice_double_separator_cannot_close_conditional.lmx | no | B | REFUSED 201 1:22 an expression that the rules of the operations refuse |
| 398 | assign_token_first_in_group.lmx | no | A | REFUSED 207 1:2 an expression that the rules of the operations refuse |
| 399 | assign_token_bare.lmx | no | A | REFUSED 207 1:1 an expression that the rules of the operations refuse |
| 415 | assign_colon_space_equal_refused.lmx | no | A | REFUSED 205 1:9 an expression that the rules of the operations refuse |
| 740 | spacing3_signstart_1.lmx | no | A | REFUSED 207 2:5 an expression that the rules of the operations refuse |
| 742 | spacing3_signstart_3.lmx | no | A | REFUSED 207 2:3 an expression that the rules of the operations refuse |
| 743 | spacing3_signstart_4.lmx | no | A | REFUSED 207 2:2 an expression that the rules of the operations refuse |
| 748 | spacing3_signalone_1.lmx | no | A | REFUSED 34 4:1 an operation waits for its second operand when its bracket or line closes |
| 749 | spacing3_signalone_2.lmx | no | A | REFUSED 34 4:1 an operation waits for its second operand when its bracket or line closes |
| 750 | spacing3_signalone_3.lmx | no | A | REFUSED 34 4:1 an operation waits for its second operand when its bracket or line closes |
| 789 | spacing5_cond_2.lmx | no | B | REFUSED 201 2:1 an expression that the rules of the operations refuse |
| 793 | spacing5_cond_6.lmx | no | B | REFUSED 205 1:14 an expression that the rules of the operations refuse |
| 795 | spacing5_sign_2.lmx | no | A | REFUSED 207 1:1 an expression that the rules of the operations refuse |
| 947 | levels_hand_atoms_sign_deeper.lmx | no | A | REFUSED 207 2:5 an expression that the rules of the operations refuse |
| 949 | levels_hand_compact_sign_deeper.lmx | no | A | REFUSED 207 2:5 an expression that the rules of the operations refuse |
| 951 | levels_hand_short_sign_deeper.lmx | no | A | REFUSED 207 2:5 an expression that the rules of the operations refuse |
| 952 | levels_hand_short_semicolon_sign.lmx | no | A | REFUSED 207 1:7 an expression that the rules of the operations refuse |
| 1099 | levels_colon_sign_semicolon.lmx | no | A | REFUSED 207 1:12 an expression that the rules of the operations refuse |

## The records that do not agree, with both graphs

### record 245 — tests/parser/current/t233_g04_address_compact.lmx — group D
oracle:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="@" body=structure fields=1
      structure fields=1
        frame head="\" body=structure fields=2
          atom "D"
          atom "field"
```
Reader:
```
structure fields=1
  frame head="x" body=structure fields=1
    frame head="@" body=structure fields=1
      frame head="\" body=structure fields=2
        atom "D"
        atom "field"
```

### record 270 — tests/parser/current/conditional_missing_colon.lmx — group B
sentence (fable): a question with no colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (the lead, 22 December: the refusal is the Reader's)
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 201 2:1 an expression that the rules of the operations refuse
```

### record 271 — tests/parser/current/conditional_missing_then.lmx — group B
sentence (fable): an absent first arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (the lead, 22 December: the refusal is the Reader's)
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 203 1:13 an expression that the rules of the operations refuse
```

### record 272 — tests/parser/current/conditional_missing_else.lmx — group B
sentence (fable): an absent second arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (the lead, 22 December: the refusal is the Reader's)
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 204 2:1 an expression that the rules of the operations refuse
```

### record 273 — tests/parser/current/slice_fields.lmx — group D
sentence (fable): thirteen lines. In a square the usual expression rules apply (grammar :915). «A colon right after a name heads a Frame; a colon with no head on its left, after a number, after another colon or at the start of the region, is an atom» (:1006), and the general rule of a head holds «regardless of the head spelling» (:343): a group before a colon is the complete head (:497: `():()`, `(flag ? 1 : 2):6`, `(a :: T):`), an indexed head too (`a[::2]:6`), an exact name too; a call is no head, so the colon 
oracle:
```
structure fields=13
  frame head="omitted" body=structure fields=1
    frame head="values[" body=structure fields=2
      atom "::"
      atom "2"
  frame head="negative" body=structure fields=1
    frame head="values[" body=structure fields=5
      atom "5"
      atom ":"
      atom "1"
      atom ":"
      atom "-1"
  frame head="emptyGroups" body=structure fields=1
    frame head="values[" body=structure fields=1
      frame head="()" body=structure fields=1
        structure fields=0
  frame head="bound" body=structure fields=1
    frame head="values[" body=structure fields=3
      frame head="?:" body=structure fields=3
        atom "flag"
        atom "1"
        atom "2"
      atom ":"
      atom "6"
  frame head="grouped" body=structure fields=1
    frame head="values[" body=structure fields=1
      frame head="(flag ? 1 : 2)" body=structure fields=1
        atom "6"
  frame head="stop" body=structure fields=1
    frame head="values[" body=structure fields=3
      atom "1"
      atom ":"
      frame head="?:" body=structure fields=3
        atom "flag"
        atom "5"
        atom "6"
  frame head="nested" body=structure fields=1
    frame head="values[" body=structure fields=1
      frame head="a[:: 2]" body=structure fields=1
        atom "6"
  frame head="signature" body=structure fields=1
    frame head="values[" body=structure fields=1
      frame head="(a :: T)" body=structure fields=0
  frame head="outer" body=structure fields=1
    frame head="?:" body=structure fields=3
      atom "flag"
      frame head="values[" body=structure fields=3
        atom "1"
        atom ":"
        atom "3"
      frame head="values[" body=structure fields=3
        atom "2"
        atom ":"
        atom "6"
  frame head="calls" body=structure fields=1
    frame head="values[" body=structure fields=5
      frame head="f" body=structure fields=1
        atom "x"
      atom ":"
      frame head="g" body=structure fields=1
        atom "y"
      atom ":"
      frame head="step" body=structure fields=1
        atom "z"
  frame head="protected" body=structure fields=1
    frame head="values[" body=structure fields=1
      frame head="`a::b`" body=structure fields=1
        atom ""c:d""
  frame head="index" body=structure fields=1
    frame head="values[" body=structure fields=1
      atom "-1"
  frame head="zeroStep" body=structure fields=1
    frame head="values[" body=structure fields=2
      atom "::"
      atom "0"
```
Reader:
```
structure fields=13
  frame head="omitted" body=structure fields=1
    frame head="values[" body=structure fields=2
      atom "::"
      atom "2"
  frame head="negative" body=structure fields=1
    frame head="values[" body=structure fields=5
      atom "5"
      atom ":"
      atom "1"
      atom ":"
      atom "-1"
  frame head="emptyGroups" body=structure fields=1
    frame head="values[" body=structure fields=3
      structure fields=0
      atom ":"
      structure fields=0
  frame head="bound" body=structure fields=1
    frame head="values[" body=structure fields=3
      frame head="?:" body=structure fields=3
        atom "flag"
        atom "1"
        atom "2"
      atom ":"
      atom "6"
  frame head="grouped" body=structure fields=1
    frame head="values[" body=structure fields=3
      structure fields=1
        frame head="?:" body=structure fields=3
          atom "flag"
          atom "1"
          atom "2"
      atom ":"
      atom "6"
  frame head="stop" body=structure fields=1
    frame head="values[" body=structure fields=3
      atom "1"
      atom ":"
      frame head="?:" body=structure fields=3
        atom "flag"
        atom "5"
        atom "6"
  frame head="nested" body=structure fields=1
    frame head="values[" body=structure fields=3
      frame head="a[" body=structure fields=2
        atom "::"
        atom "2"
      atom ":"
      atom "6"
  frame head="signature" body=structure fields=1
    frame head="values[" body=structure fields=2
      structure fields=1
        frame head="::" body=structure fields=2
          atom "a"
          atom "T"
      atom ":"
  frame head="outer" body=structure fields=1
    frame head="?:" body=structure fields=3
      atom "flag"
      frame head="values[" body=structure fields=3
        atom "1"
        atom ":"
        atom "3"
      frame head="values[" body=structure fields=3
        atom "2"
        atom ":"
        atom "6"
  frame head="calls" body=structure fields=1
    frame head="values[" body=structure fields=5
      frame head="f" body=structure fields=1
        atom "x"
      atom ":"
      frame head="g" body=structure fields=1
        atom "y"
      atom ":"
      frame head="step" body=structure fields=1
        atom "z"
  frame head="protected" body=structure fields=1
    frame head="values[" body=structure fields=1
      frame head="`a::b`" body=structure fields=1
        atom ""c:d""
  frame head="index" body=structure fields=1
    frame head="values[" body=structure fields=1
      atom "-1"
  frame head="zeroStep" body=structure fields=1
    frame head="values[" body=structure fields=2
      atom "::"
      atom "0"
```

### record 276 — tests/parser/current/slice_cannot_close_outer_conditional.lmx — group B
sentence (fable): the colon inside the square belongs to the square (docs/spec/TERNARY_AND_SLICES.en.md :28, «Nested bounded forms … have their own level»), so the question has no partner. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (the lead, 22 December: the refusal is the Reader's)
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 201 2:1 an expression that the rules of the operations refuse
```

### record 277 — tests/parser/current/slice_cannot_close_inner_conditional.lmx — group B
sentence (fable): in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): the question inside the square has no colon in its own region (TERNARY :28, «Nested bounded forms … have their own level»). «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 201 1:25 an expression that the rules of the operations refuse
```

### record 278 — tests/parser/current/slice_cannot_supply_conditional_else.lmx — group C
sentence (fable): in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): the first colon pairs with the question, and the second arm is absent before the next colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open
oracle:
```
REFUSED 207 ?:?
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

### record 279 — tests/parser/current/slice_double_separator_cannot_close_conditional.lmx — group B
sentence (fable): in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): `::` is one sign there, the slice separators, and no single colon is left for the question. D. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 201 1:22 an expression that the rules of the operations refuse
```

### record 398 — tests/parser/current/assign_token_first_in_group.lmx — group A
sentence (fable): an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side; a binary sign takes one operand on each side; the neighbours stay fields of their own (grammar :419, `f(a b - c, d)` is three arguments)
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

### record 399 — tests/parser/current/assign_token_bare.lmx — group A
sentence (fable): an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side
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

### record 415 — tests/parser/current/assign_colon_space_equal_refused.lmx — group A
sentence (fable): a colon with a space before it has no head and is an atom (grammar :1006); `=` is the comparison of the atom and the call. The record's name says refused; no sentence does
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

### record 740 — tests/parser/current/spacing3_signstart_1.lmx — group A
sentence (fable): an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left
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

### record 742 — tests/parser/current/spacing3_signstart_3.lmx — group A
sentence (fable): an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left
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

### record 743 — tests/parser/current/spacing3_signstart_4.lmx — group A
sentence (fable): an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left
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

### record 748 — tests/parser/current/spacing3_signalone_1.lmx — group A
sentence (fable): the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; nothing follows the sign, an omitted side of a sign that has a binary form is a skipped position (semantics :3524)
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

### record 749 — tests/parser/current/spacing3_signalone_2.lmx — group A
sentence (fable): the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; nothing follows the sign, an omitted side of a sign that has a binary form is a skipped position (semantics :3524)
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

### record 750 — tests/parser/current/spacing3_signalone_3.lmx — group A
sentence (fable): the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; nothing follows the sign, an omitted side of a sign that has a binary form is a skipped position (semantics :3524)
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

### record 789 — tests/parser/current/spacing5_cond_2.lmx — group B
sentence (fable): «In `flag ? a: b` the form `a: b` is now a Frame headed by `a`. The question mark has no partner, so the conditional expression is incomplete» (grammar :781). «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (the lead, 22 December: the refusal is the Reader's)
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 201 2:1 an expression that the rules of the operations refuse
```

### record 793 — tests/parser/current/spacing5_cond_6.lmx — group B
sentence (fable): a surplus colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (the lead, 22 December: the refusal is the Reader's)
oracle:
```
REFUSED 207 ?:?
```
Reader:
```
REFUSED 205 1:14 an expression that the rules of the operations refuse
```

### record 795 — tests/parser/current/spacing5_sign_2.lmx — group A
sentence (fable): a minus with a space after it adjoins nothing, so it is the binary sign (grammar :730) with its left side omitted: «A missing side in operator notation receives `nil` afresh» (semantics :3524). Confirmed by the lead for a sign that has a binary form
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

### record 947 — tests/parser/current/levels_hand_atoms_sign_deeper.lmx — group A
sentence (fable): `1 + 2` is known and folded (docs/spec/CORE.md :355). a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524)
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

### record 949 — tests/parser/current/levels_hand_compact_sign_deeper.lmx — group A
sentence (fable): a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524)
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

### record 951 — tests/parser/current/levels_hand_short_sign_deeper.lmx — group A
sentence (fable): a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524); under a colon form it is a separate field of the body, after `a` (:347)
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

### record 952 — tests/parser/current/levels_hand_short_semicolon_sign.lmx — group A
sentence (fable): a semicolon closes the short form and, as a delimiter, ends the expression (semantics :536, «commas and semicolons follow the grammar rules»); the sign after it has nothing on its left. D. an omitted side of a sign that has a binary form is a skipped position (semantics :3524)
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

### record 1099 — tests/parser/current/levels_colon_sign_semicolon.lmx — group A
sentence (fable): as record 952: the semicolon ends the expression. D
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

## Groups

A: the oracle gives a graph, the Reader refuses. B: the oracle gives `REFUSED 207 ?:?`, the Reader refuses with another code. C: the oracle refuses, the Reader gives a graph. D: both give a graph, and the graphs differ.
