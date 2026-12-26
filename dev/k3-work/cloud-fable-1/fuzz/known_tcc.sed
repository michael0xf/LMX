# The known faults of the pinned TinyCC 0.9.27, one line a fault: the C is rewritten into a spelling of the same meaning that this TinyCC
# builds right. one.sh uses it only where the road c gave a wrong answer: the rewritten C is built once more, and where every answer of
# the copy C is then the expected one, the difference is the known fault of the compiler (the verdict says known=tinycc) and no find.
# The road gc is judged as it stands.
#
# 1. (unsigned short) of a signed char value is not widened (find 4 of FINDS.md; right in TinyCC mob). A unary plus promotes the
#    operand to int first. `sizeof(unsigned short)` and the like are followed by `)`, `,` or `;` and stay as they are.
s/(unsigned short)\([^,;)]\)/(unsigned short)+\1/g
# The translator writes the TYPE as the program spells it, so the same fault stands under (uint16_t) too (seeds 50218, 50226, 50400 of
# step 2 on the kernel 223).
s/(uint16_t)\([^,;)]\)/(uint16_t)+\1/g
