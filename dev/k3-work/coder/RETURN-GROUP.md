# A group returned, a group assigned (coder, 24 December; for fable_pc; no code)

## What the books say

- LMX_semantics :1430 (docs/spec): «`(a b c) := (c d a)` supplies one left group and one right group to the infix assignment operation. The grouper does not open and reconstruct either side. The assignment consumer obtains the left PLACE occurrences and corresponding right values under its own contract.»
- :1432: «All demanded right values are obtained and retained before the first store. Place count, shape and admission are checked before writing… Matching is positional, regardless of field names.»
- html :784-787 and :1871: `return: (destination[0] source[0] reference[0])`, `return: (a [*] b, a .(1)[*] b, a * b)`; «`FlatDepth\run()` returns a group of three results».

## Question: is anything new needed

The result of `return: (x y z)` is a group, and a group is a Structure; `(a b c) := f()` takes its cells by position into the named places. So no new form of the language. In C there are two ways the kernel already uses:

1. The method gives back a Structure, as any Structure is given back; the assignment reads its cells and writes the places.
2. The receivers' places are handed to the method as hidden inputs (as the kernel does for others), and `return:` writes them.

Note: by :1432 all right values are retained before the first store; with (2) the method must keep its three values and write the places last, after every value is computed.

**Which of the two?**
