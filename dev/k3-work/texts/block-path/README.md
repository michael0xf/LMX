# A path to a named block, in the translator (25 December 2026, over 212, 222390610, after ../named-blocks-2)

`M\f + 1` with `M: f: 4 * 5` is 21 (LMX_semantics 6.2.1: «Resolve visible names and paths in their context»). The interpreter does it already (../named-blocks). `apply.py KERNELFOLDER`, walk.lm2, four places.

Only a path of plain names that ends at a Structure of one expression by a sign of C or a number; a place of that name in the Structure is the place, and no block. Its names are read from where it stands. A path to a block that reads a place or calls is refused by words: whether a method reads a name is not asked through a path, and a value so missed would be 0 in silence (see ../named-blocks-2, the 21 for 121).

Tests: block_path (nine checks; a twin that wants 211 for 210 gives 2), refused_block_path.

PROOF (RP21, macOS, 25 December, over 212, 222390610, by the short way, with wide-operands, address-row, called-pointer and named-blocks-2): generations equal, C 16dc18799ff81994; the C and text of main by the two tools the same; 255 cases asked, 255 passed.
