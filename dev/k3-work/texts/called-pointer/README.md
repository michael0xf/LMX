# A call by a place reads the place, in the interpreter (25 December 2026, over 211 with my parts before it)

`held :@SumS @(SC\sum)` declared in the DATA of a group, and `held(2, 3)` in its method: refused, «a declared value is named before it is computed at the call». A declared value is computed at the call where the method's text reads its place, and the name in front of a call was not counted as a read.

`apply.py KERNELFOLDER`, interpreter.lm2, one place. Test interpreter_called_pointer, six cases (five of them were right before). By the second count signature_inline gives the table's answer.

PROOF (RP19, macOS, 25 December, over 0e2ced3a1 by the short way, with suffix-type, control-words, wide-operands, address-row, called-pointer and named-blocks): generations equal; the C and text of main by the two tools the same; 196 cases asked, 195 passed. interpreter_called_pointer passed; the one that did not is named_blocks, see ../named-blocks.
