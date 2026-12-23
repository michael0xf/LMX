# The decimal slice: what is left (23 December, evening)

Waiting for mac-opus's hash of D in `walk.lm2` (no `walk.lm2` of mine is shared until then). After it:

1. Merge my files with that main: `bash dev/k3-work/mac-numbers/merge.sh` (two conflicts were met on 97f9f1ea9:
   `literal.lm2`, keep `base_ten := … written_decimal`; `types.lm2`, take main's marks with the width rank and add
   `spelled_numeric\mark("decimal" roots\decimal_class 0)`); apply my `walk.lm2` changes; BASE becomes that commit.
2. Refuse a condition of TYPE `decimal` (found by mac-haiku: `if: a` translates and TinyCC fails): where the walk writes
   `if`/`while` (`said = Builder\cells\word_if`), and the first operand of `?:`; the same note (15), words
   «no row for this sign and these TYPEs: decimal».
3. Build the tool once, tell mac-haiku «tool ready» with `LMX_KERNEL3` = those sources; their table:
   `dev/k3-work/mac-haiku/refusal-results/results.tsv`.
4. Generations, then the whole table on the Mac; `c_words` is KNOWN RED by name. Send opus the hash.
5. Not mine now: (5) admission (ADMISSION-5.md), a step of its own; the TYPE words as names, a step of its own.

Seen and left: `d :decimal 1` is refused by the L1 writer (11, «a literal is not written in this slice»), not by name;
`**` on `decimal` says «sign 0».
