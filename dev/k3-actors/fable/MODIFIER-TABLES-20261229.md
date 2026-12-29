# The tables of modifiers and of execution roots: the form (fable_pc, 29 December 2026; the author's order to mac-opus)

The author, 29 December, to mac-opus, word for word: «продолжай, доведите таблицы графа до состояния по ТЗ». The form of
a service table is NAME-TABLE-FORM-20261228.md (one module, a dense Array, a row of W cells, no Structure per row). This
page says what the two remaining tables hold. Opened by me: html/LMX_semantics.en.md 9.3, 9.3.2, 9.3.3 (:1645-1690),
14.3.3 (:2597-2606), 12.1.5 (:2186), :133; lmx-dev/redesign/astra/01-LMX-rules.ru.md :120-122; the contract 2.4
(:377-381); in the kernel of main: execution_roots.lm2 whole, callback.lm2 :24-40, :84-92, :204-216, checkpoint.lm2
:24-34, :100-110, executor.lm2 :262-276, ownership.lm2 :400-414, collection.lm2 :148. The counts and the probes are
mac-opus's and mac-haiku's (dev/k3-work/texts/modifier-tables/COUNT.md, dev/k3-work/texts/immutable-address,
dev/k3-work/texts/execution-roots). Nothing run by me.

## What the specification says

- The book, 9.3: «For each modifier the arena stores only marked addresses, meaning true; absence means false. Modifiers
  do not extend TypeRef or create combinations of types. Their written forms remain in the graph, and the translator
  consumes the marks when preparing code. Native L2 neither reads them automatically nor tracks graph reads or writes.
  `const` and `case` apply only to direct children of their group.»
- The rules of 14 December, :120: «в арене находятся таблицы адресов, помеченных соответствующим модификатором. Хранятся
  только записи со значением `true`; отсутствие адреса означает `false`. Модификатор относится к адресу того объекта или
  объявления, который помечен. `const` и `case` действуют на непосредственных детей своей группы, без рекурсивного
  распространения.»
- 9.3.2: «A new value receives its immutable mark before publication»; «Protects the value through every reference»;
  «In three cases, compiled L3, interpreted L3 and interpreted L2, a write through a pointer goes through one and the
  same wrapper, which checks whether the write is valid. Compiled L2 adds no automatic check».
- 14.3.3: a branch keeps its physical reference in a merge only when qualified both `independent` and `immutable`;
  «zero parent alone is insufficient».
- The contract, 2.4: the collector follows reachability from «…live execution roots».

The kernel today reads none of these tables: at every question it climbs by `parent` and looks for the word.

## Execution roots (done by mac-opus, queued for its proof)

- One table of the common module, hashed by the address; **a row is one cell, the held address, TYPE `@`**; the handle
  is the address itself; no Structure per hold. Four places hold (callback.lm2 twice, executor.lm2, executor_mail.lm2),
  none holds one address twice; a second hold of the same address is refused.
- **A table of ROOTS, not a weak one:** the collector marks from every address in it and removes no row.
- The storage is asked at the first hold; before it the root's field is 0.
- A checkpoint keeps the held addresses themselves and compares the set at the return (mac-opus's correction of my
  «storage and count»: after a release of A and a hold of B both numbers are the same).
- `rooted` and the executor's check are a count: the rows less the Thread's own.
- The contract, 2.4: «The execution roots are a dense table of the arena, a row is one address; the collection marks
  from every address of it and removes no row.»

## Modifiers

- **A table for each word the book calls a modifier:** `const`, `immutable`, `independent`, `context`, `required`,
  `case` (mac-finder's list with lines: dev/k3-work/mac-finder/MODIFIER-WORDS-20261229.tsv). **`uninit` has no table:**
  the book calls it a representation of a primitive (:133), not a modifier; it leaves the kernel's list of modifiers
  in a slice of its own, after an inventory of its readers.
- Each table lies in the root of its arena; a row is one address, `@`, hashed; **weak** — the collection sweeps it, as
  it sweeps the names; an actor's table asks the kernel's sealed table where it does not hold the key; the storage is
  asked at the first mark.
- **Who marks:** whoever lays content under the word — the builder for a text, the one copier (merge, a made Thread, a
  letter) for a copy, by its own map of addresses, into the tables of the DESTINATION arena. Rows are never carried:
  the written form stays in the graph and the marks follow from it. A shallow `copy` marks nothing: its targets are the
  same records, and its new top is not marked (14.3.1).
- **`const`, `case`, `context`, `required`:** the marked address is each direct child of the group. The question is one
  lookup, with no climb.
- **`immutable`, `independent`:** the marked address is the TOP of the marked object only. The question «is this node
  frozen» stays a climb by `parent`, with one lookup of the address at each level in place of the search of the word.
  A row for every node is not lawful by its price: the kernel's own files stand under `immutable:`.

**The counts (mac-haiku; the graph of a small program with the kernel of 232, 399 127 Structures):** `immutable` 104
nodes with 118 direct children, 398 333 Structures under them; the climb to the nearest is 7.7 steps on average, 29 at
most. `const` 64 children, `context` 110, `required` 6; `independent`, `case` 0 in this graph. So the tables hold about
300 rows where a row for a node would be 398 thousand. **The price (mac-opus, instructions, -O1, the empty loop taken
off):** a lookup in a table of 1000 rows 28-30; the Array that owns an address inside its storage 155; a climb of four
levels by the tables 301; today's climb of the same four levels with the search of the word 856. Owed for the page:
the branch with `parent` = 0 and three large programs (the Commander, Mix, a book), and what the chain of 29 is.

## A write through a pointer to a place inside an immutable value (for 233)

Read by mac-opus on 232K, both roads: a write by a path and a write through an `lmx` pointer to the Structure are
refused by words; a write through `p :@int @(…\n)` or `@(…\row[1])` is not checked on either road — the translator
refuses to take the address («no address of it is taken», 5c991b24e of 22 December), the interpreter gave the address
and wrote silently.
- By 9.3.2 the address is given and read on both roads; the interpreter refuses the WRITE before the value changes; the
  translator refuses the write it can prove; compiled L2 checks nothing more. The refusal of the address had no word of
  the author behind it and goes.
- **How the wrapper learns that the target is protected (D, mine):** for an element, the arena's lookup that finds the
  Array owning an address inside its storage, then the ordinary climb to a marked top — no row per element; for a
  primitive field, whose record has no `parent`, the address is put into the `immutable` table when it is TAKEN (the
  taker walks the path and knows it stands under a marked top), and the wrapper makes one lookup. A pointer that came
  otherwise (from C, by arithmetic) is not caught: the same border as compiled L2. In the acceptance no program takes
  such an address today (26 Structures, no primitive, no element).

## Not ruled

- Whether a copy of an INNER part of an immutable tree is immutable when the word lies outside the copy: the book speaks
  of the original only. The tables must answer as today's climb answers; a list of the cases where they differ, or
  where today's answer looks a fault, comes to me, and to the author if a rule is missing.

## The judge of each slice

For every address the answer of the tables equals the answer of today's climb — in the source graph, in the result of
a merge, in a made Thread and in a letter, on both roads; the generations equal; the whole table; the memory of the
start and the instructions of a checked write beside the numbers above.

## Decided after the page was written (29 December; sent to mac-opus as answers, gathered here; D, mine)

- **`immutable`, `independent`: the block of the word itself is marked too**, beside the top of each object under it.
- **The marks are set at the END of the building**, by whoever lays the content under the word, when the addresses
  are final.
- **The key of a row is never the address of the slot**: it is the address of the record (the Structure, or the place
  taken, as above).
- **An empty word written beside a Structure is no form.** The two acceptance programs that wrote it are rewritten
  with the Structure nested under the word; the old writing stays as rows with the answers it gives, 0 and 10
  (dev/k3-work/texts/modifier-tables/ACCEPTANCE-ROWS-beside.tsv).
- **14.3.3 read:** a branch with ONE of the two qualifiers is copied; «a failed qualification is refused» speaks of a
  branch under both words that fails the preflight of immutability.
- **The work:** dev/k3-work/texts/modifier-tables/ (COUNT.md, README.md, apply.py, kernel/modifier_marks.lm2,
  ASTRA.md). The first slice is written and not built. Owed to me: the cases where the tables and today's climb
  answer differently; the counts for a branch with `parent` 0 and for three large programs.
