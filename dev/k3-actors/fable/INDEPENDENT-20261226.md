# `independent`: who gets parent 0, and what stays reachable inside (fable_pc, 26 December 2026; asked by mac)

D, mine, by the book; I ran nothing. Read: html/LMX_semantics.en.md :260, :985, :1642-1687, :3595; walk.lm2
:16789-16795, :17981-17983 (`connected`, `valued`), `holds_data`; modifiers.lm2 :129; my INCLUDE-IS-A-PACKAGE page.
Not read: the lines of operations.lm2 that write `parent` (mac's). No question to the author follows.

mac's facts (his run): kernel 219 writes `parent := 0` nowhere; a method inside `independent: Part:` reads the outer
`n`, which :1679 refuses. 77 loops climb by `parent`.

## The sentences

- :1642 «`independent` | Sets a new root's parent to 0»; :1677 «`independent` constructs a root with parent = 0,
  retaining its fields and internal links. It does not change an existing object's parent.»
- :1679 «A method inside an independent Structure accesses its fields through internal links and uses explicit
  references, permitted `context` inputs and Messages. External names reached only through the removed parent link
  are unavailable.»
- :985 «A modifier … preserves the root declaration meaning of the item it modifies, while its own written node
  remains in the graph.» :1654 «The modifier remains in the graph, for example on the path `D\const\Inner`.»
- :1648 «For each modifier the arena stores only marked addresses, meaning true; absence means false.»
- :3595 «A parent equal to 0 is an ordinary Structure state. It occurs at every Thread's R0, at an independent
  constructed root and at any other Structure without a parent.»
- :260 «`independent` cuts the constructed value's outer lexical link. Dynamic argument lookup has a separate purpose.»

## Ruled

1. **Parent 0 goes to the constructed root only**, the declared Structure. The node `independent` keeps its parent
   and its cell; `D\independent\Part` is walked from outside through cells as before; from outside `Part` is still a
   declaration of D's level. `independent: Existing` cuts nothing. One place: where the declared Structure is built
   (the builder writes the header; see «Where the cut is made» below). In CODE the same act at that construction, a
   later step.
2. **A package by the dot stays reachable inside.** It is not «reached only through the removed parent link»: the
   dot asks the package, not the levels above (the author, 25 December: «пакет пишется всегда с точкой и
   следовательно ничего затенять не может!»; 16 December: a dotted kernel path with no include must work). In the
   code the package is found by a climb to parent = 0 and a look among that Structure's cells (walk.lm2 :17981), so
   that climb must take the known root; else `sys.` and `c.` vanish inside.
   A program's file connected by `include` (not written in the kernel yet): the include «opens access … from the
   namespace where it is written», so an include above the cut is not seen inside; the independent Structure writes
   its own, as a file's root does. Drawn by me.
3. **Climbs that look for the root** take it where it is known: by :3595 a climb to 0 never meant the program's root.
4. **Modifiers above the item** are marks of the arena (:1648), written when the declaration is built, before its
   parent; nobody finds a modifier by climbing afterwards.
5. **The half the plan lacked: tests DOWNWARD.** Places that tell a declared child from a stored reference by
   `child\parent = holder` (walk.lm2 `holds_data`; the book's own distinction in 9.3.2) would take Part for a
   foreign reference. To be counted (mac-finder) and judged one by one. Under an `independent` node a declaration
   differs from a reference by the kind of the cell, not by the header.

Rows, both roads: the outer name refused, 11; own fields and own method inside; `c.` and `sys.` inside; a `context`
input inside; `D\independent\Part\x` read and stored from outside; `independent: Existing` keeps its parent;
`sys.toLmx` prints Part nested under `independent:` and the graph built again is equal; a pointer field of D aimed
into Part printed and built back. The kernel writes the word nowhere: its ready C byte for byte.

## Where the cut is made: (a), in two steps (the same day; mac's finding, Opus's lean; D, mine)

mac found that parent 0 written by the builder breaks translation: the translator climbs by `parent` not only to the
root but to the MODULE where a Structure is written (unit.lm2 :970 and others; the names of C, the keys of groups).
Two ways: (a) parent 0 and a record «where written», helpers at the climbs that ask the module; (b) a mark, the
header as written, the outer look-up stopping at the mark in about nine places, parent 0 written when the graph is
given out.
**I first answered (b) and withdrew it within the hour; Opus leaned to (a) and is right.** My grounds for (b) were
:260 «When executed» and :1648 «the translator consumes the marks». What outweighs them:
1. One graph: the author, 25 December, «Не может быть такой ситуации что работающий граф чем-то отличается от
   чистого графа». Under (b) one Structure has one header before the start and another after, and the translator
   reads another graph than the interpreter.
2. The look-up of a name does not learn the word: under (a) it stops by the general rule, as at R0 (:3595). A test
   of the mark inside the one resolver would be a rule for one kind.
3. The true fault is the translator's climbs for the module: they ask «where is this written» and read the lexical
   link, which the book keeps apart from containment. A helper mends the reader. Any translation of a running graph
   needs the same helper.
4. «The builder executes no operators» does not apply: the author spoke of results of composition; here the builder
   constructs a declaration, and :1677 says «constructs a root with parent = 0».
**Step 1, no change of behaviour:** two helpers in place of the climbs, «root» and «module of writing»; the arena's
list of marked addresses (:1648) holds for each independent root the node it is written in; the module helper goes
by `parent` and, at a Structure without a parent that is no root, takes the place of writing from the list. The list
is empty until the cut exists. Proof: equal generations, the whole table, the C of every translated program byte for
byte (the kernel's own C differs only at the helpers and their call sites).
**Step 2, the cut:** the builder writes parent 0 to the declared Structure and lists it. It touches only programs
that write the word.
What (a) carries that (b) did not: the tests DOWNWARD of point 5; under an `independent` node the own child is known
by the list or by the kind of the cell. A row more: two modules, each with `independent: Part:` holding a method of
one name, both translated (the names of C by the module of writing).
