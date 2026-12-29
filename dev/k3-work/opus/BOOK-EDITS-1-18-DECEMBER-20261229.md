# The sentences of html/LMX_semantics.en.md that our commits of 1-18 December took out or changed: read by opus, 29 December 2026

From finder's table (dev/k3-work/finder/BOOK-SENTENCES-CHANGED-20261229.tsv, part 1): 62 lines of 15 commits. Style, links and moves are not named here.

## The author's own later word stands behind them (docs/DECISIONS.md)

| Commit | What changed | His word |
| --- | --- | --- |
| d7493cff7, c50747a2f | full checks of L3 and of the interpreter → no more than the JVM | 14 and 16 December, #no-more-automatic-checks-than-jvm |
| c85b3a339, c2c20719a | native or interpreted is chosen for a Thread at `endturn`, not for each call | 18 December, the rule of the interpreter and native code |
| be721f4a2 | a number without a suffix takes its TYPE by a table of spellings | 17 December |
| 252b35d33 | «For the reverse `b := u`, equal current lengths alone are insufficient» removed: `[3]int` takes a `[]int` that holds three | 23 and 29 December: «Принимаются только случаи, когда статично заданному присваивается совпавшее динамически заданное» |

## To be read against his words (fable_pc)

| Commit | Was | Now | The question |
| --- | --- | --- | --- |
| 15f509477 | «In interpreted integer operations an exact result that does not fit its type is refused» | the low bits are kept, as in the JVM | a consequence drawn from the limit of the checks, not his sentence: did he say it of the overflow? |
| 15f509477 | «`u16(256) → u8` fails for range rather than wrapping to zero» | removed | the same, of a conversion |
| 6e91c7f8f | «A registration takes effect from its place onward … before it the word is an ordinary name» | removed | is it said elsewhere, or did the rule go? |
| 30066a184 | «System operations live under the ordinary group `sys.*`; their member names are not globally reserved words» | removed, the message says «html» only | where does the rule stand now? |
| 38cf1e32a | «The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists» | removed | where does the rule stand now? |

6e91c7f8f is settled: the sentence «A registration takes effect from its place onward…» was OURS (6f9feb14e, 16 December), so its removal the next day took nothing of the author's.
38cf1e32a is settled: «The known-package inventory…» stands in the grammar; only its twin in the semantics was removed.

## The grammar, the guide, and the commits that only added (all 28 commits of 1-18 December read by their diffs)

The author's words stand in the message of the commit, for the very case:
6264c8d7e and 867771f99 (names, the builder refuses only what prevents it), 9dd8d7017 and a5d7375b8 (a unary operation adjoins, a binary one is separated, the line break), 627858193 and b7e963412 (the semicolon), f66b87685 (`?:` has three parts), 39e580ad6 (how the builder computes; replaced on the 17th by be721f4a2), d7493cff7, c50747a2f, 2b71461e3, 15f509477 (the limit of the checks), c85b3a339, c2c20719a (the mode of a Thread), 6f9feb14e (`required`).
426b3d3e0 and b165068e4 follow from his «Унарные операторы примыкают всегда». 6a597a1f5: an explanation of a word.

Ours, with no word of his for the case (to fable_pc):

| Commit | The sentence | From where |
| --- | --- | --- |
| 08f8b425e | the head of a one-operand sign is the name of its form: `++var`, `var++`, `var@`; before it stood «`counter++` has head `++`» | a check of ours (CHECK-A-20261217); it REPLACED a sentence of the book |
| c4ed3a0e0 | «`a \ b` is three values, the middle one being the scope, and `a\ b` is an error» | a ruling of ours from two sentences of the book |
| e8e8707a8 | B, C: «An omitted input gives no type: … the call names it, `T := type(x)`. The automatic input takes no position in an ordinary call»; the example `identity(type(x) x)` was replaced by `identity(x)` | our rulings A-D of 16 December; `identity(type(x) x)` was the book's own example |
| e8e8707a8 | D: «The condition is the first complete expression of the arguments» | the same rulings |
| 252b35d33 | see above | |
