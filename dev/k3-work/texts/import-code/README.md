# `import:` in a method, for 230

`python3 -I apply.py KERNELFOLDER` (walk.lm2, interpreter.lm2), over the stack of 229.

Rule: LMX_semantics.en.md :377 and 15.3.2. An `import:` exposes the root constant declarations of its sources, Structures among them, and runs nothing. Written among the lines of a method it acts for that method; what it exposes is nearer than what the group of the method holds.

What changed:
- the walk passes the line over; the search of a constant begins at the method; a call by a bare name asks the imports of the method first, then the levels as before;
- the interpreter passes the line over, finds the method or Structure by the same search, and reads an imported constant from its source. An assignment does not ask there, so a constant stays read only.

Measured with merge-held and dispatch in one build (k232): generations 2 and 3 equal, 48 graph prototypes, strict pointers clean; Mix 27.63 G instructions against 27.70 G for the stack of 229 alone, so the search costs nothing that is seen.

Owed, refused by words as before:
- `(1)read()`, the occurrence of a name that two sources give (book s0377/02a, due 9);
- an `import:` in a block inside a method.
Not asked: s0377/01b.
