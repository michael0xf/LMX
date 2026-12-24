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

## The question beside, after finder's list (`dev/k3-work/finder/FORWARD-REFERENCE.md`, 9f44674e5; read, nothing run)

**What the kernel's own text does** (99 files joined in the byte order of their names, tool.lm2:134-150):
- 39 files write `import: @layout` BEFORE `layout:` is declared, only because `layout.lm2` stands in the middle of
  the alphabet; about 1695 names of its records are used through those imports.
- 16 fields inside the `layout:` registry name a C record declared further down in it (`arena :@KernelArena` at
  :112, the record at :180; `OperationList`, `LowerText`, `WalkState` …).
- The other 25 of the script are false alarms: locals in code, and heads of paths (`L1Headers\cells\nth(…)`).
- In the tests, each a text of its own: none.

**What the text says** (the author's and the book's; finder found no sentence that permits a forward name):
the author, 29 Nov: «чистый граф позволяет непосредственные ссылки-атомы только по лексическому дереву назад и
вверх. То есть этим не парсер занимается, а транслятор- интерпретатор. Но проверяет»; the book :853 «A method
described earlier in DATA can use a later sibling after that DATA has been completed before the method's
execution. This does not permit an earlier direct DATA atom to refer forward to a declaration not yet visible»;
:856 «An unresolved word does not retroactively become a reference because a matching declaration later appears».

**My reading (D).** Two kinds. What a method uses (its signature, its locals, its calls) is read once the DATA
around it is complete, and may be a later sibling: the 228 locals and every input are of this kind. What is bound
while DATA is being built, in order, may not look forward: a direct atom, and the value record the Builder's `owed`
makes for a DATA field `p :@Model 0`. By the letter `import: @layout` written before `layout:` is such an atom too.
**So the kernel is more lenient than the rule in two places, and neither gives a wrong product today:** the
translator does not CHECK «назад и вверх» («Но проверяет» is owed), and `owed` binds a DATA field to a Model
written after it.

**Decision: nothing of the kernel changes now.** The rule is not in question, so nothing is asked of the author; but
the mend touches the kernel's own 39 files and its registry, so by his word of 20 Dec it is told to him and not
hurried. When it is taken, in this order: (1) the kernel's text in the order of dependence, the registry first, as
`src/` has it by components, so that the 39 become backward; finder's script on that order should then give 16;
(2) the 16: the records put in order, and a pair that points both ways written by a path from the registry, the
book's own way (:856 «An explicit path starting from an already available object can reach a later field of that
object»); (3) only then the translator's check and `owed` not binding a DATA field forward, with speed's case 3
restated. Simple parts: finder's script on another order; the reordering of the registry (mechanical, the C byte
for byte apart from order).

## Observed (haiku, tree 06613c4ca, which does NOT hold speed's mend; not run by me)

A program with a root Structure named `KernelLmx`, even one that only declares it, is refused at translation with
11: «the conversion table has no route from the TYPE of the value to the TYPE of the place» and «the kernel of the
graph is not the program's own». **The capture is real: a rule refuses a program for a name it had every right to
use.** This is the BEFORE. The AFTER, owed: the six programs on a tree with speed's mend (aae6246ec: `owed` reads the
level's `import:`; waiting declarations 228 → 1, and that one a name of the C door), each giving the control's value.
The first control (`Plain:` with `int: a 7`, `return: Plain\a`) was accepted, built and died at run with 134, «the
graph holds no place for the input of the method»: a finding of its own, sent on to Opus by haiku; the control is
rewritten in the shape of tests/holder_field.lm2.

**The BEFORE in the shape of holder_field** (haiku, same tree without the mend; translation / build / run):
`Plain` 0/0/7 (control), `LowerText` 0/0/7, `NeedTable` 0/0/7, `WriterForm` 0/0/7, `KernelLmx` refused at translation
with 11 (the two sentences above); the only-declared one not run yet. So with 4 or 1 kernel declarations of the name
the product still gave the right value, and with 197 the translation is refused. Whether the kernel's own C differed
in the three that passed was not compared; with the mend in, it no longer matters.

**The AFTER** (haiku, the tree and tool of j150 with speed's mend; not run by me): all six programs translate, build
and give 7: `Plain`, `LowerText`, `NeedTable`, `WriterForm`, `KernelLmx`, and the one that only declares `KernelLmx`.
Outside the program's own functions the C differs from the control's in 4 lines (6 for the only-declared one): the
lines of the text and of the owner's index, which follow the program's own text. **The ruling is proved by a run:
before, a root Structure named `KernelLmx` was refused with 11; after, it is the program's own Structure.**

## Superseded on 24 December by the author's word

«зачем построителю графа нужны вообще типы-структуры? Что он от них хочет? … А зачем построителю указатели?» (my chat;
LMX_blog entry of 24 December). The builder looks up no Structure for a TYPE and stores no address; a written path
stays as written. So the ruling above («`owed` gives the answer the walk gives») stands only until `owed` and `aimed`
leave the builder; see COMPILED-CODE-AND-THE-GRAPH-20261224.md, its last section.
