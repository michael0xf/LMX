# A path to a named block, in the translator (25 December 2026, over 212, 222390610, after ../named-blocks-2)

`M\f + 1` with `M: f: 4 * 5` is 21 (LMX_semantics 6.2.1: «Resolve visible names and paths in their context»). The interpreter does it already (../named-blocks). `apply.py KERNELFOLDER`, walk.lm2, four places.

Only a path of plain names that ends at a Structure of one expression by a sign of C or a number; a place of that name in the Structure is the place, and no block. Its names are read from where it stands. A path to a block that reads a place or calls is refused by words: whether a method reads a name is not asked through a path, and a value so missed would be 0 in silence (see ../named-blocks-2, the 21 for 121).

Tests: block_path (nine checks; a twin that wants 211 for 210 gives 2), refused_block_path.

## Turned round, 25 December (opus: it cost 4.4 % of the calls of 214)
The first form asked every path «do you end at a block?» before its own answer: 461 606 asks in one translation of the kernel. Now the ordinary walk of the path is asked first, and the question stands only where it has ended at a Structure and a value is due (`state\block_due`, set where a path stands as an operand; `out\path_block` tells the text stage): 139 asks. Calls of one translation of 213 (Mac, calls_mac.sh): 213 2 461 509 685, with this 2 460 848 012. layout.lm2 and walk.lm2; over 213.

PROOF of the first form (RP21, macOS, 25 December, over 212, 222390610, by the short way, with wide-operands, address-row, called-pointer and named-blocks-2): generations equal, C 16dc18799ff81994; the C and text of main by the two tools the same; 255 cases asked, 255 passed.

PROOF of this form (RP23, macOS, 25 December, over b1a3a1c75, which is 213 with the author's patch of the doors; together with ../entries): generations equal, C 85b3da6a21829ac4; 266 cases asked, 266 passed. The C of main differs in nothing but the field `address` of ../entries; its text is the same.

Again over 214 with the parts after it (RP26): generations equal, C db6d74ada03bc328, 289 of 289.
