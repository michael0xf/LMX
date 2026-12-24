# `context:` in the interpreter (24 December 2026)

Over 72a6c2f31 (201) with ../number: `apply.py KERNELFOLDER`, layout.lm2 and interpreter.lm2. The plan is dev/k3-work/sonnet/CONTEXT-INTERPRETER.md; the rules are html/LMX_semantics 17.3.

- A frame knows its `caller`. No ordinary look-up reads it; only the three uses below do.
- **A line in the code** (`context: x :int`): the place is made where the line stands; with no value it takes that of the caller's nearest place of the name.
- **An input** left out: the actual, the active frame of the same declaration, its own value, and last the caller (17.3.2).
- **A name declared under `context:` of an outer level**: it stands for the caller's place itself (a link: frame and number), chosen once at the entry (17.3.4). A write goes there; where the caller declares the place without `context:`, it is refused by the translator's words. Where no caller has the name, the lexical source.
- "What the caller sees": its own places, those of its lexical owners, then what its own caller sees. The nearest one decides, writable or not.

Refused with 15, not guessed: an Array filled from the caller's place, or linked to one declared without `context:`; a name of a TYPE block under `context:` of an outer level that no caller has; and the end of the search in a run that machine code began, for its caller is not known here.

Test interpreter_context, nineteen cases (the kernel before: 1). With every expected answer of the first sixteen spoiled, all sixteen fail; 17 to 19 came of a comparison with the compiled side (sonnet).
