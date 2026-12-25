# Named blocks, the second slice: a block that reads a place or calls (25 December 2026)

The two apply files stand INSTEAD of those of ../named-blocks (each holds the first slice too), over 212 with wide-operands, address-row and called-pointer: `apply_interpreter.py`, then `apply_translator.py`.

`twice: k * 2`, `Now: Tick\next()`, `both: m * 10 + k` are written now. Such a block is written as a part of the method that names it, so what the method needs of the graph is recorded for the method. The condition is that every name in the block means the same from the block and from the method: one place, or one Structure (Walk `alike`). Else it is refused, 15, «a named block with a name that is seen otherwise from the method»: a local place that hides a name of the block. A variable of the root is refused so too; it is refused in a method without any block («name NaK»), so nothing is lost by the block.

**A wrong value that the first try gave, and why it does not now.** A declared value (`k :int source\five()`) is computed at the call only where the text of the method reads its place. Read only through a block, `k` was held for unread, and the compiled program gave 21 for 121 with nothing said; the interpreter refused. Both questions («does the method read this name», Walk state_reads_to_int, Interpreter reads) look into a named block now. The first slice cannot give it: it refuses a block with a place.

Tests: named_blocks_read (ten checks; a twin that wants 74 for 75 gives 6), interpreter_named_blocks_read (four). A place with no value read through a block is refused by the same words as without it (seen, no row).

LEFT: a path to a block, `M\f + 1`, in the translator; a name hidden by a local.

PROOF (RP20, macOS, 25 December, over 212, 222390610, by the short way, with wide-operands, address-row and called-pointer): generations equal, C 5edc00cf32ddc4af; the C and text of main by the two tools the same; 227 cases asked, 227 passed.
