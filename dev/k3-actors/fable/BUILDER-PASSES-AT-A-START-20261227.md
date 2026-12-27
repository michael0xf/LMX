# The builder's passes at every start: what the stored text can and cannot hold (27 December 2026)

D, mine, for 228; asked by Opus. No code. The figures are speed's, on the tool of 226
(`dev/k3-work/speed/phases/README.md`, d0710b8a8): an empty program costs 11.63 G instructions; reading the stored
text of the kernel's graph 28.2 %, the builder over what was read 20.0 %, `continued` with the tool's own part
17.2 %, `continued` once more for the program's four lines 15.9 %.

Read: `kernel/builder.lm2` :1-140 and the heads of `literal`, `settle`, `owed`, `aimed`, `blocked`, `typed`; the
book, semantics :909; grammar 6.2; my notes of 24–26 December on the builder (the four conditions, the value under
`@`); the decisions on the start. I ran nothing and did not read the bodies of the six steps beyond their heads.

## 1. What the passes put into the graph, and why the start does them again

The reader gives what is WRITTEN: a spelling for every name and every number, a Frame for every head. The builder
turns writings into records (`builder.lm2`, the head of the file and of each step):

| Step | Writing | Record |
| --- | --- | --- |
| the walk | a spelling the reader read | the one spelling of this arena, the slot renamed to it |
| `literal` | a number or a text as written | the typed record of its value, «or stays where no TYPE holds it» |
| `settle` | `name :T value` that its TYPE admits | the record `{T value}` under the declared name |
| `owed` | `name :@Model 0`, the Model a Structure of this graph | the null pointer `{@Model 0}` |
| `aimed` | `name :@T @path`, and a bare `@` over the path of a method | the pointer `{@T address}`; a method's is listed in the arena for its machine address |
| `blocked`, `typed` | the values of a block headed by a bare `@`, by a system TYPE, by a run of `@` over one | records of the block's TYPE |

**None of it is information the text lacks.** The text written after them says every one of these things, in the
writing the book gives for it: `a :int 5` IS the record `{int 5}` named `a`. The passes are the road from that
writing to the record.

**What makes the start do them again** is one sentence of the author's (8 December; the head of `builder.lm2`):
«The parser itself knows no TYPE». A text, whoever wrote it and after whatever, is read into writings; a record
comes only from the builder. Reading and building is the one way from a text to a graph, and it is `sys.fromLmx`.

## 2. No writing can hold the result, and none is needed

**No.** A TYPE written where a literal stands is exactly `a :int 5`, and it is the builder that reads it. Any
writing from which the READER could make a record would be the parser knowing a TYPE; that is the second mode in
substance, whatever it is called. And the writer may not choose a cheaper writing either: a group and single
declarations are different graphs (today's ruling on the path through a group), and a comment is a cell. So the
stored text stays what it is, readable LMX, the same on every platform.

**None is needed, because the price is not in what must be done but in how it is done.** The reader spends 3.3 G
instructions on a text of about 4.5 MB (the size is from my pages of 24–25 December; speed has the exact one):
about 700 instructions for a byte. The builder spends 2.3 G over the same cells, and `continued` 2.0 and 1.85 more.
What the book asks of the builder is local and small: each step looks at ONE cell, its kind, its head and at most
one name. So:
- each cell is asked once: the four steps `owed`, `aimed`, `blocked`, `typed` each begin by asking the cell's kind
  and name; one look serves all four;
- what is a fact of a Structure is asked once for the Structure, not for each cell under it in each pass (speed's
  `is_method`, 18.6 %, is the first of these and goes into 227; whether a level declares is another);
- the judge is exact and cheap: the stored text and the C of the tool byte for byte as before, and equal
  generations. No rule, no format, no row changes.
This is speed's circle, the slowest place first, and it is where the 48 % of reading and building goes down.

**The author's own road to a ready graph is not proposed.** The graph tool («Инструмент на LMX принимает готовый
граф и создаёт код, строящий его точную копию», for the start of the kernel's binary) is lawful and is neither a
binary image nor a second format. For the WHOLE kernel it means a C of the graph's own weight in the tool and in
every `start: full` product; I judged it «not at all» on 24 December for that reason, and nothing measured since
changes it.

## 3. `continued` over the old cells: what a new root name can change

By the rule of names, almost nothing:
- **A bare word is a link backward and upward.** Semantics :909: «A direct reference atom can resolve backward and
  upward through the visible lexical tree … An unresolved word does not retroactively become a reference because a
  matching declaration later appears». A name that arrives later changes no bare reference of an old cell.
- **A system TYPE is not a name of the root.** `a :int 5`, `int: a := 5` and every literal are settled for good; a
  later root name cannot touch `literal`, `settle` or `typed` over a system TYPE.
- **A later duplicate of a root name changes nothing before it.** Grammar 6.2: «from the point where a same-level
  duplicate appears, access requires an occurrence number».
- **The one thing it can change: a reference under `@` that has found nothing yet.** A value under `@`, and a head
  `:@Model`, sees its level whole (the author's front page; my note of 26 December), so a target may stand later;
  the third of his four conditions (25 December): «Цель, объявленная позже по тексту, доделывается в конце
  построения, до запуска любого кода; если она не нашлась, это отказ словами». Those are the cells that `owed`,
  `aimed` and `blocked` left as written because the name was not there.

**So `continued` owes the old cells one thing: the cells that still WAIT. Nothing else can change, exactly.**
The code walks every old Structure to look for them (`arena_root_from`: «Under those only a declaration that
waits for its Model can change when a name arrives, so they are walked for that step alone»). The walk is where
the 17.2 % and the 15.9 % go. If the builder keeps the waiting cells as it builds — a list in the arena, as
`aimed_addresses` is kept already — `continued` visits that list and builds the new cells, and never walks the old
ones.
- For the kernel's own text I expect the list to be empty: the kernel names nothing of a program. The builder
  counts already what the old cells took from a new text (`settled_out`); **the first thing to learn is that number
  at the tool's two `continued`s** (speed or finder, one run). If it is 0, the two walks find nothing at every
  translation.
- The list is working state of the build, not a second graph: it is not written into the stored text, and a start
  from the text makes it again in the walk it makes anyway.
- Judge: the same as above (text, C, generations), and a row where a waiting cell of an earlier text is completed
  by a later one, which the list must not lose: `x :@Later 0` in the first text, `Later:` in the continued one.

## What this gives, in speed's own table

| Phase | Today | By this page |
| --- | ---: | --- |
| reading the stored text | 28.2 % | the same work, cheaper by the circle |
| the builder over what was read | 20.0 % | the same work, each cell asked once |
| `continued`, the tool's own part | 17.2 % | the new cells and the waiting list |
| `continued`, the program | 15.9 % | the new cells and the waiting list |

## Not asked of the author

Nothing here changes a rule or a writing. Section 3 follows from the book's rule of names and his four conditions;
sections 1 and 2 from «The parser itself knows no TYPE». The bounds Opus gave stand: two start modes, the graph as
written, no copy beside it, no image of the arena.
