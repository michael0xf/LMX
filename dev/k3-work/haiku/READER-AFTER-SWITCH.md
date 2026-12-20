# Reader list for after the switch (haiku)

Forms that the kernel-3 Reader refuses and that the lead has placed on this list. Nothing here is fixed in the Reader; the
writer tests keep the expected C of each form. Source of the refusals: coder's test `dev/k3-work/coder/kernel-3/tests/pair.lm2`,
which reads each text by `Reader\arena_source_count\read` and `Builder\arena_root\graph` on main 373c0153a, each text in a body.

## Valid forms the Reader must read (top first)

- `[2 * 2][3]int: sm` and `[2 * 2]@int: sa2`: the head of a typed block with squares. The first is "a word glued after a closing
  bracket", the second "an @ glued on both sides". Eighteen cases of Sonnet's `tests/extents.lm2` wait here, with their answers.
- `x :[2 * 3]int` (and `m :[2 3]int`): a local whose TYPE goes on after its squares. The Reader reads the TYPE to the first blank,
  so a blank inside the square ends it (reader.lm2:1308: "a declaration whose TYPE goes on after its squares in another form").
  Sonnet's extents wait for this one.
- `items[index](0)` and `items[index]: 0`: a call with an indexed callee; the short form bounds the body of any head ("The same
  nesting rules apply to every head", html/LMX_grammar.en.md:327). The statement test (`tests/l1_emit_stmt.lm2`) has no check for
  them: they return with the Reader's form (the Reader refuses both today: `READ no unit`).
- `h: a[1](2)` and `h: (a + b)(1)`: "a bracket glued to what is no word" (the lead).

## Refused today, with the Reader's message (coder's list)

- A declaration whose TYPE is not a plain word: `h: f :int() 1`; `h: f :int(a int) 1`; `h: x :int[3] 0`; `h: x :@[2]int 0`;
  `h: x :@[N]Lib\T 0`; `h: y :type(sample) 0`.
- A declaration whose TYPE goes on after its squares in another form: `h: q :[](3)int 0`; `h: x :[n]@(m)T 0`; `h: m :[2 3]int 0`.
- A declaration whose TYPE does not begin with a word: `h: s :"text"`; `h: f :() 1`; `h: f :(a :int, b) a + b`.
- A quoted text glued to what follows it: `h: `a b`\c``; `h: `a``b``.
- A dot that no word holds: `h: a(1).b`.
- A word glued after a closing bracket: `Point :: [2]int`.
- An expression that the rules of the operations refuse: `h: - - a`.

The eighteen further texts in coder's test are meant negatives and are not on this list.

## Seen in the writer tests on the switch

- The dereference target: `\ (f\p) := 3,` is the old spelling (a leading backslash starts from lexical scope); the case is
  `(f\p)@ := 3,` (the postfix `@`), expected `(*(f->p)) = 3;`.
- `return: (cast: (int) (2.5 * 4.0))`: the Reader folds the product during construction (html/LMX_semantics.en.md:179), so the
  writer prints `10.0`. The case uses a double formal (`x * 4.0`); `float_fold` keeps the folded value as a case of its own.
- `@int: item @base[1]`: the value is a cell of a typed block that is no name. The writer dropped it in silence. The case is
  `@int: item := @base[1]`; a check for the refusal of the unnamed cell is to be written (the writer refuses it with its place).
