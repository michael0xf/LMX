# The imprint: one C file that builds the part of its graph (Coder, 22 December; before any code)

## Sentences

- «One tool of the kernel, written in LMX, takes a ready LMX graph and creates LMX code that builds an exact copy of it. That code
  is ordinary LMX: the translator translates it with the rest, and compiled it builds the graph without parsing. The kernel uses
  the tool for one thing only: the start of its own binary, for exactly the part of the kernel that is carried to another platform
  as generated C and completes its own build there. A graph built so differs in nothing from the graph that `sys.fromLmx` gives»
  (`docs/spec/CORE.md`, the graph is data).
- The same place: «A program's graph is built from its text by `sys.fromLmx` and then only walked».
- The part (the author, 21 December; fable_pc's rule): every place a read written in the C can reach, and the Structures on its
  path; a Structure of the part keeps its full length, the fields nobody reads are absent.

## Mine, to be accepted or changed

1. **Which product.** Only the kernel's: its recipe says so by one field of its own (no command word, no flag). Every other
   program starts from its text as today.
2. **The start.** The kernel's binary ALWAYS builds the part and reads no text: the stub calls the builder where it reads the text
   now; R0 is unchanged. «Text if it stands, else the part» keeps two sources that can differ: a stale text beside a new binary
   gives wrong field numbers without a word.
3. **The record (Sonnet's step).** `sys.compile` answers `reads` beside `c` and `errors`: for each graph read the walk wrote, an
   Array of field numbers, the root's first.
4. **Names and TYPEs.** Both come from constants of the C. A name of a cell of the part is the text of its spelling, which the
   command interns as the Reader does (`Names\arena_bytes_count\intern`). TYPEs are not copied: the class has a method that interns
   every description it holds, a system TYPE by its offset (`graph_put.lm2`, head). No name of a cell outside the part is made.
5. **Absent** is a slot that is 0 (one new command of `graph_put`: skip n slots). Consequence: the walk of a graph answers
   `short` at a 0 cell, so `sys.toLmx` of the part is refused. I would keep the refusal: a text that left the holes out would lose
   the positions, and restoring it would read wrong places. «It prints the part» needs a spelling of an absent field, which is a
   matter of the language.
6. **The text product.** The `lmx.lmx` the tool writes is the graph of the program it translated, read from sources: it does not
   change, and the generations compare it as before. The seed of the kernel becomes `lmx.c` alone.
7. **The circle** (the class is written from the graph and must stand in the same C). In `tool.lm2`: translate; write the class
   from `reads`; append it as the last module of the graph; translate again. The paths do not move, the root is one cell longer
   (the class's own slot is absent in the part), and the second `reads` must equal the first, else the tool refuses. The kernel is
   translated twice (about 50 s more). One translation instead would be a change inside the walk and the unit: later, if wanted.

## Trial and proof

Trial, independent of Sonnet: the graph tool given a graph and the 19 places of the count writes the class of that part; each place
of the set reads alike in the copy, every other slot is 0; a read of a 0 slot aborts in the trial
(`Records\owner_index_method_input_to_ref` returns it silently today). Proof: an export with `lmx.c` alone, no text; compiled, it
translates the sources to the same C byte for byte, and its product does the same again.

Not checked yet: that no walk of the kernel over its own arena (collection, the name index) fails on a 0 slot; that a module
appended after the program file's cells leaves R0's exit value as it is.

## After fable_pc's check and the lead's word (22 December, 01:00)

Accepted and tried: an absent field is the language's skipped position (the Writer needed a mend: it lost them); the tool stays the
author's, and the part is first made a graph (`kernel/graph_part.lm2`). For the 19 places: 31 cells kept, 1,272 skips.

His two questions, before the circle:

1. **How the first translation names the builder that is not there yet.** By a stand-in of its own: a file of the kernel that holds
   one module and nothing else, `Imprint: start: arena :@KernelArena; return: @KernelLmx; build: return: 0`. It reads no place and
   reaches nothing. The stub calls `Imprint\start\build(arena)`; where that answers 0 it reads the text as today, so every program
   but the kernel is as it was, with no mode in the stub. The recipe's field names this file; the tool, on its second translation,
   takes in the file's place the class the graph tool wrote under the name `Imprint` (the class has the same head).
2. **Where the module stands to the root's last expression.** Where the stand-in stands, among the kernel's files: it is replaced in
   place, so no path moves, the root keeps its length, and the root lines of the program stay last. This takes the place of «appended
   as the last cell»: nothing is appended.

The condition that the builder reads no place is checked, not assumed: the second `reads` must equal the first, else the tool
refuses. The commands of `graph_put` are in the unit from the first translation; only the class is new in the second, and its calls
give every input.
