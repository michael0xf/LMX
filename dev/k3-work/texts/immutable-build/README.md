# `immutable:` is checked when it is built, for 231

`python3 -I apply.py KERNELFOLDER` (graph_transfer.lm2, unit.lm2, interpreter.lm2, layout.lm2), after merge-held.

Rule: LMX_semantics.en.md 9.3.2: «Stored reference to an external object | Require an already immutable target; do not traverse it». `const:` is not named there and is not asked. Before this part the kernel took such a branch in silence; opus found it by one row of merge-held.

- Translator: once a tree, beside the sources of `import:`; refused by words, code 11.
- Interpreter: once a root, before the first method runs.
- The kernel's own cells are passed over: they were asked when the kernel was built.
- CODE is not entered. An `immutable` value made while a method runs is not asked yet: owed.

What it would refuse was counted first: nothing in the kernel, the libraries, the patterns or the books (dev/k3-work/mac-finder/IMMUTABLE-REFS-20261228.tsv, read again by a search of mine).

Proof (k243, over 96304a03b with the seven parts of 230): generations 2 and 3 equal, C c3b762ce3eff34fa, 48 graph prototypes, strict pointers clean. Eight rows, the programs by mac-haiku. Two rows of merge-held are refused earlier, with other words: ACCEPTANCE-CHANGED.tsv.

The interpreter's half: tests/immutable_interp.lm2 (by mac-haiku) reads nine texts and runs them by the interpreter. With the check 0; by the tool without it 1, the number of the first text that should be refused. A program of the table cannot ask this: the translator refuses it before it runs.

Seen beside it, an older fault: a reference to a name in a second `immutable:` block of one level has no spelling for sys.toLmx, and the translator refuses the program; the interpreter runs it (mac-haiku's imm_other_ref).
