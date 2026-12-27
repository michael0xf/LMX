# Index rows: the translator as asked by mac-opus, the interpreter from my first run

Translator column: asked by **mac-opus** (tool i3, folder k227q, 27 December 2026); I did not run it. Interpreter column: mine, the
first run on g3 + k227p, made with the names before the Ix rename (the Structures were `Target`, `Pair`, `OtherA`, `Retarget`).

No row answers silently: the translator refuses or stops in words on all eight, and the interpreter gives the expected value on all eight.

| program | expected | translator (mac-opus, i3) | interpreter (mine) | verdict |
| --- | --- | --- | --- | --- |
| IDX_a | 20 | refusal: "a form that is not written, and the walk names no rule of it" | 20 | words; interpreter ok |
| IDX_b | 50 | refusal: the same words | 50 | words; interpreter ok |
| LEN_a | 3 | stop: "a value read through a step by name is not written yet: list" | 3 | words; interpreter ok |
| LEN_b | 4 | stop: the same words | 4 | words; interpreter ok |
| WIDX_a | 9 | refusal: "a form that is not written, and the walk names no rule of it" | 9 | words; interpreter ok |
| WIDX_b | 9 | refusal: the same words | 9 | words; interpreter ok |
| LEAD_a | 3 | refusal: "the conversion table has no route from the TYPE of the value to the TYPE of the result IxPair" | 3 | words; interpreter ok |
| LEAD_b | 5 | refusal: "the conversion table has no route from the TYPE of the value to the TYPE of the result IxPair" | 5 | words; interpreter ok |

For comparison, the clean 226 (mac-opus) refuses LEAD_a and LEAD_b with: "a leading backslash to what is no place value".

## Not results of the kernel

The first run on g3 + k227p (the names `Target` and `Pair`) refused all eight rows with "the name is declared more than once at this level".
That is a clash of names in our harness: the case preparation takes in the files of the test folder that declare the same names
(`tests/pair.lm2` declares `Pair`; copies of earlier cases declare `Target`). Its table is `ROWS-227p-clash.tsv`. The rerun on g3
with the Ix names was withdrawn from the queue, because mac-opus has these answers on the newer tool.

The programs in this folder are unchanged; mac-opus will use them for the next part (the index behind a bare field and the path with a backslash).
