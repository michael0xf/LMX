# The address of a method that reads the graph: half a page before the code (mac-opus, 25 December 2026, for opus; over 213, 6487dcdc4)

Two wants, one place. Read in the code; nothing is built.
A. THE INTERPRETER cannot give machine code the address of such a method, though the program has an entry for it (running, parser_service).
B. THE TRANSLATOR refuses such an address where the signature is not that of Calls\Body or Calls\Host (the MCP server of 25 December: `@(ai_dispatch.message\dispatch)`).

## 1. How it is today
A method that reads the graph takes a hidden first argument, `lm0_graph`. Its address is that of an ENTRY with the public signature (walk.lm2 state_entry_to_int, state_entry_text_to_int; unit.lm2 writes it after the methods). The entry finds the graph from its own input `lexical`, the top of its chain of parents: so only a signature with such an input has an entry.

## 2. A: a FIELD of the row, and not a row more
You said yes to a row with bit 8 bound beside the method's own. Reading the binding I would rather have one field more in KernelNativeRow, `address :@`: the entry's C function, 0 where the method has none. Why: a method's own row is held in the arena as {row N}, one cell, and four places ask for exactly one cell (native_rows carried, interpreter coded and by_row, tables read); a second row would need a second cell or a second table, and the start would bind two rows by one path. With a field the binding does not change at all: the interpreter's `coded` gives `address` where it is not 0, else `entry` where `takes` is 0, else it refuses as today. Cost: a word a row, and `, 0` in the C text of each.

## 3. B: an entry for any signature, only where it is needed
- WHEN. Whether a method reads the graph is known only after all are written (the closure in unit.lm2). So the walk records whose address is taken, and the unit, after the closure, writes entries for those of them that read the graph and have none. A method that does not read it keeps its plain address: the C of today's programs and of the kernel does not change by B.
- THE GRAPH. With no `lexical` the entry asks the running Thread: Thread\ref_lmx\current(), its graph.
- NO RUNNING THREAD (C calls it on a thread of its own, an interrupt, after the end): no graph can be given. By words and exit 16, before the method begins. Never a null handed on.
- A THREAD MADE BY sys.thread has a COPY of one Structure as its graph; machine code that reads the graph reads it by the places of the program's root, so the copy is no graph for it (native_rows carried says the same). The entry asks that the running Thread's graph is the program's root; else by the same words, exit 16.
- HIDDEN PLACES of an outer owner: as today's entry makes them; where it cannot, the refusal of today stands.

## 4. What it costs
B costs a program an entry for each such address, and at run a question for the Thread at each call through it. A program that is refused today pays nothing it had before.

## 5. Asked
1. The field instead of the row: yes?
2. Exit 16 where no Thread runs, or its graph is a copy: yes? C has no other way to be told, for the result of a callback has no value that means «not called».
3. fifth: the start binds as before; what fifth must know is that a taken address counts as a reader for the closure of what the start reads. Shall I write that line now?

Tests: running, parser_service by the second count; the server's own form, a callback of another signature that reads a place of the root, compiled (its value) and from an interpreted method; the same callback called on a pthread: exit 16 by words; a program that takes the address of a method that reads no graph: its C byte for byte as before.
