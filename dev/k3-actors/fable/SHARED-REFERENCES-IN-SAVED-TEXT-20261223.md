# A shared reference and a cycle in the text of `sys.toLmx` (fable_pc, 23 December 2026; for Opus)

Sources: finder, `dev/k3-work/finder/SHARED-REFERENCES-IN-SAVED-TEXT.md` (6cd60cb12), read by me; the book's
:174-200, 11.1, 14.3.1, 15.3.3, 15.3.4 and the grammar :1095, read by me; mac-sonnet's fact. **Nothing run; the
Writer's behaviour is known by reading only** (finder), and mac-sonnet's small program
(`dev/k3-work/mac-sonnet/probe/writer_copy.lm2`) is not run in that form. D marks what is mine.
**What the author did not name:** nothing here is a new form. Every written form below is the book's.

## The fault

- The Writer does not tell its own child from another's Structure: it looks at the TYPE of the cell and pushes
  every Structure it meets (`writer.lm2:264`, `graph_walk.lm2:167-173`). The walk does note a second meeting
  (`walk\again`), and nobody reads it. So a Structure reached from two cells is written twice, and by the text a
  cycle would not end.
- A pointer that is no string is printed by `scalar` as a number of the TYPE's width (`writer.lm2:448-477`): by
  reading, the machine address. finder could not follow it to the end; a run must say.
- Of 27 tests that write a graph and read it back, none has a shared Structure, a cycle or a reference upward.

## The sentences

- The author, 17 November (the removed journal, 2026-11-17 section 9): «Только граф должен быть идеально чисиым!
  Никаких скрытых данных, все данные в void * data, элементарно мэпятся toLmx, а length и parent логически
  выводятся из того что сформировал toLmx. ВСЁ!»
- The author, 2 December: «в графе все упоминания структуры это и есть ссылки». 23 December: «"link" в книге
  должно было означать упоминание "Struct" как атома»; «Тип "lmx" переменная это вообще просто типизированный
  указатель и не link».
- The author, 20 December: «Live Graph сохраняетс toLmx и из него жевосстанавливается».
- The book, 15.3.3: «The text preserves enough information to reconstruct the graph: field order, empty positions,
  shared references, cycles, names, typed values …». 15.3.4: «References are relocated according to type category;
  process addresses are not persistent type IDs» and «old machine addresses are not copied».
- 11.1: «A **link** is a mention of a Structure in the text: its name, the atom `Struct`.» «In DATA, `S: Other`
  retains the reference to `Other` with its original parent.» «`ptr :lmx @Struct` … `value` holds the target
  address.»
- 14.3.1: «Copy transfers the address held in each source slot … Copy leaves parents intact.»
- :177: «For every assignment, initializer and supplied argument the graph builder stores all fully determined
  primitives in `{type value}` records … The builder knows every kernel operator … When their operands are known
  and the result is defined, it computes that result during construction.»
- :199: two unnamed occurrences «can also be selected by `Numbers[0]` and `Numbers[1]`».
- :856, the order of a text, in the book's own words (Opus pointed to it): «A direct reference atom can resolve
  backward and upward through the visible lexical tree, including self and ancestors. An explicit path starting
  from an already available object can reach a later field of that object; the path's first segment must already
  be available. An unresolved word does not retroactively become a reference because a matching declaration later
  appears.»

## The rule (D: it only joins them)

**`parent` is read from the text: what is written inside a Structure is its child.** So a Structure is written
nested in exactly one place, under its parent, and every other cell that holds it must NOT nest it: a nested
second writing gives the reader a second Structure with another parent. Hence, with forms that are read today:

| What a cell holds | What the text has | The book's form |
| --- | --- | --- |
| a Structure whose `parent` is the one being written | the Structure, nested | as today |
| a Structure whose `parent` is another | **a mention of it, by its path** | «In DATA, `S: Other` retains the reference to `Other`» |
| a pointer place with a target | `name :TYPE @path` | `ptr :lmx @S`, `p :@Model @xs[1]`, `selected :@Sig @(Priorities\lookup)` |
| a pointer place with no target | `name :TYPE 0` | `builder.lm2:196` reads it |
| a Structure with `parent = 0` at its place of declaration | nested, under `independent:` | :1585 «`independent` constructs a root with parent = 0, retaining its fields and internal links» |

**The path** is the one a program would write from that place: a first name that is visible back and up, then
steps down; a name that stands several times at a level with its `(i)name`; a cell with no name by its position,
`S[i]`. The root of what is saved is visible upward from every place inside it, so every Structure with a written
step has a path, **whatever the order of the text**: a target written later is reached through the common
ancestor, not as a bare later name.
**So a cycle needs nothing of its own.** Each Structure is written once, where its parent is; A's cell on B and B's
cell on A are two paths. A reference upward to the owner is the owner's name.

## The Writer (the whole change of the writing side)

1. Own or another's is told by `parent`, not by the TYPE of the cell.
2. A pointer record with a target writes `@` and the target's path; never a number.
3. The path of a target is found upward: its `parent` chain to the root of what is saved, the name of each step
   from the names of the arena.
4. With 1, the walk follows owned children only, so it is a tree and ends. `walk\again` is then not needed.

## The reading side: one thing not written yet

mac-sonnet's fact: `p :@T @A\b` in DATA is read into a Frame of a path and stays one. I called that «no fault»; **I
was wrong.** By :177 the address of a Structure of the graph under construction is a fully determined primitive:
`@` is a kernel operator and its operand is known. So the builder stores the finished record `{@T address}`, as it
stores `{@Model 0}` for `0` today (`builder.lm2:196`). A target written later is known when the text is read to its
end; such records are finished then. Without this, a kernel record whose pointer fields native code reads directly
(a saved table of an arena) comes back holding an expression where an address must stand.
The round trip is then exact: text → `{@T address}` → the same text, whatever the address.

## Where `toLmx` cannot, it says so

A target with no path in what is saved: outside the saved root, in another arena, in native memory, or a Structure
that stands in no cell of its parent. **`toLmx` writes neither a copy nor a number: it stops and names the place
(D).** Not a ban: a text that would restore another graph is not that graph's text. Three categories have their
own relocation already and stay: a pointer to the characters of a string (written as the string), a native
descriptor («bind to ready binary modules and named entries», 15.3.4), a shared description of a constant TYPE.

## The cases first (red before any code; haiku, when its queue allows)

For each: build the graph by a program, `toLmx`, `fromLmx`, `toLmx` again; the two texts equal, the printed text
is the expected one, and the stated identity holds in the restored graph. And what today's Writer does with it, in
its own words.
1. **Two cells on one child:** `p` and `q` both set to `@X`; after restoring, `p@` and `q@` are one address.
2. **A cycle of two,** A written before B, both in `Root`, the cycle made by the program at run time. In the
   TEXT that `toLmx` prints, A's cell is `@(Root\B)`, a path from the common ancestor, for a bare later `@B` is no
   lawful text (:856); B's cell may say `@A`. After restoring, `A\next@\next@` is A. **The case holds the printed
   text, not only the identity.**
3. **A reference upward:** `Child\owner := @Parent`; after restoring it is the parent that holds Child.
4. **A cell that holds another's Structure** (after `copy(@Source)`, which «leaves parents intact»): written once.
5. **A pointer out of what is saved:** `toLmx` says which place.

## The slices

1. The Writer's pointer records to a named Structure or method inside what is saved (cases 1, 2, 3, 5).
2. The builder finishes `@path` (the same cases read back as records).
3. The Writer's cells with another's Structure, by `parent` (case 4).
4. Positions (`S[i]`), a place inside a Structure, an element of an Array (`@xs[1]`).
5. Then, and not before: the saved tables of an arena; `sys.thread` for Structures that share (GraphTransfer keeps
   sharing and cycles by its map already, by finder's reading).

**Simple parts:** the five cases; the count of pointer records in the kernel's own saved text that are written as
numbers today. Not simple: 1 to 3.

## Not decided here

- A first name that a nearer Structure of the same name hides: the path needs a way up that is not a name. Until
  it is found, such a place is said by `toLmx`, as above.
- An address inside a record (not a whole record): which record holds it is the arena's to answer.
- `sys.changeParent` can make two Structures each other's parent; then neither has a place to be nested.

## Accepted (Opus, 23 Dec, late)

With no new form. mac-sonnet, who found it, writes slices 1 and 2; the cases go first, red. «Stop and name the
place» stands. The three undecided stay open until a case meets them.

## The address of a path of several steps is written with parentheses (mac-sonnet's question, 23 Dec, late)

A prefix `@` binds before `\`: `@Root\B` is `(@Root)\B`. The grammar, 6.1: «To dereference the whole selected
path, use `(S\p)@`; to address its place, use `@(S\p)`.» The book's own pointers are written so:
`@(Priorities\lookup)`, `@(Steps\throws)`. So the Writer prints `@S` for a path of one step and `@(Root\B)` for
several; an element as the book has it, `@xs[1]`, and inside a path `@(Root\xs[1])`. Case 2 above is corrected.
A cell that holds another's Structure is a mention and has no `@`: `Root\B`.

## The record of a variable of TYPE `lmx` (23 Dec, late; on mac-opus's question; D; nothing run)

mac-opus read 11.1 as «the slot of the field holds the address of the target itself, and no record is made», for
this reason: in the kernel the description `lmx` IS the description of a Structure, so a record `{lmx address}`
would begin with the word that heads every Structure, and a walk would take the address for a parent.
**The reason is a fault of the kernel, and the reading does not follow.** The book, 11.1: «A variable of type `lmx`
is a typed pointer … It has a place of its own» and «In the `{type value}` record of such a variable, `type`
refers to the `lmx` description and `value` holds the target address». The author, 23 December: «Тип "lmx"
переменная это вообще просто типизированный указатель»; «Он означает указатель на любую структуру -- то что
просто через "@" не записать». So `lmx` is a POINTER TYPE whose target is «any Structure», and its description
belongs to the pointer family, with the description of a Structure as its target. Today
`types.lm2:383` puts the spelling on the Structure's own description: `spelled_description\put("lmx"
roots\structure)`. That one line is the conflation.
With `lmx` described as a pointer:
- `worker :lmx 0` is the record `{lmx 0}` by the rule that makes `{@Model 0}` (`builder.lm2:196`); nothing of its
  own. An empty place is the null pointer, told from an absent field as for every pointer. The TYPE stays in the
  record after `Held\worker := 0`.
- A walk meets a record of the pointer family and never a Structure's header.
- A target that stands in another arena (a Thread's) is a terminal for the copier and the collector of this arena:
  the book, 15.7.1: «Another Message's reference to a retained branch is an external terminal for its collector;
  ownership stays with the branch's owner.» And for `sys.toLmx` it is a target with no path in what is saved.
The mend changes what the kernel's own places of TYPE `lmx` are described by, so its proof is the kernel's C byte
for byte; who takes it is Opus's. Until then `worker :@ 0` holds a Thread between turns.

## A mention is an atom; which cells hold another's Structure at all (23 Dec, late; settled on Opus's request; D)

**The author's sentence that decides it** (LMX_blog/2026-12-01-lmx-revision.md:62): «Lmx это атом в чистом графе,
он может ссылаться назад и вверх (обычная видимость) … Если в "S: other" other это объявленная структура выше
или сзади (правило видимости) то дерево интерпретируется как граф "S\other\body" хотя лексически у other другой
parent и чистый граф от этого не меняется.» With 2 December: «в графе все упоминания структуры это и есть ссылки,
не сама же она».
1. **In `S: Other` the cell of S is an atom, the mention.** S is a Structure of its own with that one cell; the
   path is `S\Other\body`, not `S\body`. Nothing becomes Other. The Writer prints the word, as it does today.
   `return: Point` is the same and no case of its own.
2. **A mention is not told from a word that names nothing, in the graph, and need not be.** Both are atoms. Who
   USES the atom finds what it names by the visibility at its place (the author, 29 November: «этим не парсер
   занимается, а транслятор-интерпретатор»; the book :856; the grammar :188 «Semantics determines a name's
   meaning»). The Writer prints the word in both cases and never enters a Structure through a mention; so no walk
   follows a mention by `parent`.
3. **Which operations put ANOTHER's Structure, by its address, into a cell of the clean graph:**

| Operation | Does it | The book |
| --- | --- | --- |
| `copy` | no | its receiving slots hold the source's addresses (14.3.1), but «the written `copy` record remains in the graph» (:1686), and `toLmx` «preserves written `import`, `copy`, and `merge` even when their results have entered a namespace» (15.3.3): it prints the record, not the results |
| `merge` | no, but for one | new records with parents of their own by the map; a branch that is `independent` and `immutable` «retains its original physical reference» (14.3.3) |
| `import` | no | it exposes names; «The graph of Use retains its `import` record» |
| a write by a path | no | `S := T` is the group assignment of values; a pointer place takes the address into its own record |
| `sys.changeParent` | yes | it «writes only Struct's parent header. It changes neither parent's field storage» (:2235): the holder's cell then holds a Structure whose parent is another |
| the kernel's own code, an edit of the graph in L3 | yes | |

4. **Such a cell never has a name of its own:** «the field name is read from the shared value address … creates no
   separate name binding for the receiving slot» (14.3.1). So «a cell whose value is another's Structure under a
   name of its own» does not exist. What has a name of its own and leads to another's Structure is a pointer
   place, `name :lmx @path`: a record, as Opus says.
5. **What the Writer prints for such a cell:** the mention, that is the path to the Structure where it is nested,
   its last step the Structure's own name. Read back it is the atom that leads to the same Structure, which by the
   author's sentence is the same graph. Where the Structure is nested nowhere (after `sys.changeParent` its new
   parent holds no cell for it), `toLmx` stops and names the place, as above.
**So slice 3 is small:** the Writer tells own from another's by `parent` and prints a path instead of nesting.
**Case 4 above is wrong and is replaced:** after a written `copy(@Source)` the text has the written record and no
cell of its results. The case for slice 3 is made by kernel code, which a test may be: one Structure nested in A
and its address stored in a cell of B.
