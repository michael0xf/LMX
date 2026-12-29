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
