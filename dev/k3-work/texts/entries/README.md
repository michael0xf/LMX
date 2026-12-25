# entries: the address of a method that reads the graph (mac-opus, 25 December 2026; over 213, 6487dcdc4)

C, or machine code, calls a method by its address. Where the method reads the graph of the program it takes a hidden first argument, so its own address is of no use to C: what is given is an ENTRY, a small C function with the public signature, which finds the graph and calls the method.

## What it does
1. **The interpreter gives machine code the address of such a method.** The row of a method (`KernelNativeRow`) has one field more, `address`: the entry's C function, 0 where there is none. The binding of rows does not change. `running` and `parser_service` give the table's answer by the second count.
2. **A path that ends at a method is the method's address in the interpreter too** (`bind(child lexical\drain)`), as in the translator; at a block of one operation or number it is the block's value, as before.
3. **An entry for any signature**, and not only for that of `Calls\Body` and `Calls\Host`: `qsort`'s comparer, a handler of the HTTP package. The unit writes it for a method whose address is taken and which reads the graph, once that is known; a method that reads none is given by its own address, and its C is as before.
4. **The graph is the running Thread's.** Where none can be given the program stops by words, exit 16, before the method begins (fable_pc's two causes):
   - no Thread of the program runs there, for C calls on a thread of its own: refused by the rule, 15.5.1;
   - the Thread has a graph of its own (`sys.thread`): not written yet, for the machine code reads by the places of the program's root. The question is asked of the graph (`arena\program_graph`, set at the start), never whether the Thread is the first.

## What stays refused
`method_ref_hidden`: a method that writes the INPUTS of the method that calls C. I had let the entry make those places for any signature and took it back: `calls := calls + 1` was lost, while the same method called directly writes the caller's own; the program built and gave another number in silence (`refused_callback_hidden`). fable_pc, 25 December, by 17.2, 17.3 and 17.3.2: it stays refused, for the owner may be active and machine code cannot find its frame.

## OPEN: a general signature called while the owner is active (older than this part)
A method of the signature of `Calls\Host` writes a bare name `calls` of the group above. The entry gives it a copy filled from the graph (fifth's percall), never the cell of the graph.
- As the body of ANOTHER Thread this is right, and `tests/running.lm2` proves it by intent (`isolation`: child and parent write it, the caller's stays 11).
- But a program may keep the address in a place and call it itself, `entry :@Calls\Host @(lexical\bump)`, `entry(@Data)`, while `run`, the owner, is active. By 17.2 the active place is due. The interpreter answers so: 6, then 7. The compiled program gives 6 and 6, in silence. The programs: `open/entry_own_place.lm2`, `open/entry_own_seen.lm2`.
- Mended in part by ../entries-handed: such an address is refused where it is kept, called or given to C. What is left: `open/entry_own_through.lm2`.

## How
- `walk.lm2` writes after the name of a method whose address is taken its usual mark and then a second one, with the entry's name; `unit.lm2` keeps the one that is due, after the closure over what is written. When all is written, the methods addressed that read the graph get their entries, which may put more on the work list.
- A method that the running tool's own C holds (kernel/splice.lm2) has no numbered mark, and none is added: found on the MCP server, not on the tests.

## Files
`apply.py KERNELFOLDER` lays it by words: layout, native_thunks, interpreter, stub, calls, walk, unit. Four rows in ACCEPTANCE-ROWS.tsv.

## A row has five words
`tests/native_rows_call.lm2` walks the printed table by words and had four a row: it fell (139) in opus's trial of 215 on Linux; my proofs had not run it. Mended here (six places and two comments). With whatever touches KernelNativeRow run the four that read the rows: native_rows_call, rows_interpreted, native_row, interpreter_sizes.

## Checked, before the proof
- The four tests, compiled: 0, 16 by words, 7 with no entry in its C, refused. By the interpreter: `callback_graph` 0, `callback_foreign` 16 by the same words; `callback_plain` is refused there for another cause (`c.pthread_t`).
- The MCP server in its form of this morning (the input `letter` left out), which 212 refused: builds, three entries, its own check.sh ends 0.
- NOT run: the stop in a Thread made by `sys.thread`. By reading, the interpreter refuses earlier, for the copied method has no row.

PROOF (RP22, macOS, 25 December, over 213, 6487dcdc4, by the short way): generations equal, C a50655924a84d987; 264 cases asked, 264 passed. The C of main differs from that by 213 in nothing but the field `address` of the rows (one line of the struct, one value a row: taken off, the two are equal); its text is the same. Again over b1a3a1c75 together with ../block-path (RP23): generations equal, 266 of 266.

Again over 214 with the parts after it (RP26): generations equal, C db6d74ada03bc328, 289 of 289.
