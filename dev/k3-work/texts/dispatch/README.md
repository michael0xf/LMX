# `dispatch(methods, code, args)`, for 230

`python3 -I apply.py KERNELFOLDER` (modifiers.lm2, walk.lm2, interpreter.lm2, layout.lm2), over the stack of 229.

Rule: LMX_semantics :2321 and fable_pc's reading in WALK-NOTES section 80. The branches of the `case` groups are asked in the order written; the first one that has the method `code` and takes every element of `args` is called. An element goes to the input of its name and must have its TYPE, nothing is converted; an element with no input disqualifies the branch; an input with a value of its own may be absent. The name of a branch plays no part.

- Translator: the branch is chosen at translation and called as an ordinary call; where none fits, it is refused by words.
- Interpreter: the same choice at the call; where none fits, the implicit failure `interpreter`, which can be caught (program di9, answer 7; the translator refuses that text, so it has no row).
- An element written `x :int 3` is now handed as the value of x by the interpreter in `call(@A @C)` too. Before, only `x := 3` was.

Proof (k233, with merge-held and import-code in one build): generations 2 and 3 equal, C 2b82615444be4d92, 48 graph prototypes, strict pointers clean. Twelve rows in ACCEPTANCE-ROWS.tsv, books g1081/02a and 02b among them; the ten programs that give a number give the same one by both roads.

Owed, refused by words: the methods, the code or the elements given by anything but a name written in the text; an element that is a Structure (it needs `satisfies`).
