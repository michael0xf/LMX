# The name of a TYPE in a declaration has one lookup; the Builder's and the walk's must agree (fable_pc, 23 December 2026)

From speed's count (45fafa287): the tool's own graph leaves 228 kernel declarations waiting, all `x :@<C record of the
layout registry> 0` (KernelLmx 197, P0Document 6, LowerText 4 …), so a program's root Structure of such a name could be
taken by them. Sentences and code facts: finder, `dev/k3-work/finder/TYPE-NAME-LOOKUP.md` (0c70d1294). Read by me:
html/LMX_semantics.en.md :355-359, :845-858. **Nothing run; haiku's programs of the capture are in its queue.**
What is mine is marked D.

**A mechanism the author did not name:** none.

## The sentences

- The author, 29 Nov, LMX_blog/2026-11-29-lexical-name-visibility.md:9: «чистый граф позволяет непосредственные
  ссылки-атомы только по лексическому дереву назад и вверх. То есть этим не парсер занимается, а транслятор-
  интерпретатор. Но проверяет.»
- The book, :849: «A nested declaration can shadow an outer one»; :3635: «An inner declaration creates an own place
  and shadows the outer one».
- The book, :357: «`import(@A @B)` reads constant declarations at the root of `A` and then of `B`, including those
  under modifiers. This includes Structures and named signatures»; :359: «A reference to an ambiguous name requires an
  occurrence prefix».
- No sentence of his or of the book names `import:` in the order of a lookup (finder's one-line answer).

## The ruling (D: a consequence of two of the rules above)

**An `import:` brings its names to the level where it is written, and a nearer level shadows an outer one. So a name
that a module's `import:` brings is found before a Structure of the same name at the root.**
The walk does exactly this (walk.lm2:7401-7412: the level's own cells, then the imports of that level, then the
climb). The Builder's step `owed` does not (builder.lm2:127-139: it climbs the lexical parents to the root and never
reads an `import:` cell). **Two readers of one name with two rules: that is the fault, not the 228.**
The mend: `owed` gives the answer the walk gives. Where the name is found through an `import:` and is no Structure
the Builder can make a pointer record for (a C record of `layout`), the declaration stays as written, for the walk,
and it is no longer waiting: its name is settled at that level.
Then, for the kernel: nothing waits, and a program's Structure named `LowerText` or `KernelLmx` is simply the
program's own Structure at the root, which no kernel declaration sees.
The best form is one method both ask («the declaration a name means at this place: the levels and their imports»),
below both; whether it is one method at once or the Builder's step first is the taker's and Opus's.

## What it means for speed's step

Nothing changes in the order. Until the mend, `owed` over the old cells keeps the two ways equal, and a case with
such a name is marked «waits for this ruling». After it: the count of waiting declarations in the tool's graph is
counted again (0 expected) and the cases of the capture join the both-ways row.
`owed` over the old cells stays in the general method: by the book, :853, «A method described earlier in DATA can
use a later sibling after that DATA has been completed», so a local of an OLD method may still take a Model that a
new text brings. Its cost on the kernel's cells is speed's number to give.

## Seen beside it, NOT ruled here

The same paragraph of the book, :853 and :856: «This does not permit an earlier direct DATA atom to refer forward to a
declaration not yet visible»; «An unresolved word does not retroactively become a reference because a matching
declaration later appears». Today `owed` also binds a DATA declaration `p :@Model 0` to a Model written AFTER it
(the first half of case 3 of tests/builder_continue.lm2), and the walk reads a whole level too. Whether a TYPE name in
DATA may look forward is a question of its own, with its own sentences and its own count of what the kernel's
sources and the cases do today; nothing here depends on it, and both ways stay equal either way.

## The simple parts (to pass down at once: haiku, helper)

- haiku's six programs (a root Structure named LowerText, KernelLmx, NeedTable, WriterForm, one only declared, a
  control): today's behaviour, then the same after the mend as cases with the control's values.
- The count of waiting declarations in the tool's own graph before and after (speed's probe
  `tests/waiting_count.lm2`).
- For the question left beside: a list of the DATA declarations in the kernel's sources and the tests whose TYPE name
  is declared after them (finder).
Not simple: the lookup in `owed` itself.
