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
   declaration of D's level. `independent: Existing` cuts nothing. One place: where the declared Structure is built.
   In CODE the same act at that construction, a later step.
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
