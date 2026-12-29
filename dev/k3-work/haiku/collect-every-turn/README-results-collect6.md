# collect-every-turn: the table for Astra (haiku, 30 December 2026; the run collect6)

Sixteen cases on each tool, one case at a time, all exit 0. Tool 232 (kernel 7a222fa51) and tool 233K (kernel refs/opus/233K, build tree equal, 105 files). Peak = Maximum resident set size of the case run, from /usr/bin/time -v; elapsed = wall clock. Table: results-collect6.tsv.

## What the numbers say

- Merge does not grow the memory. With merge(@S ()) (two sources, as the book asks) the peak equals the control within noise: 10000 turns 182968 vs 183824 KiB on 232, 155136 vs 155452 KiB on 233K; 20000 turns 293376 vs 294516 KiB on 232, 266856 vs 267324 KiB on 233K. The earlier difference of about 20 MB came from the one-source form merge(@S), which the interpreter took without a refusal; that run is void.
- The compiled road keeps flat memory: control 3316 to 3428 KiB on 232 and 4120 to 4248 KiB on 233K at 100 to 20000 turns; merge 4068 to 4084 KiB on 232 (100 to 20000 turns) and 4120 to 4268 KiB on 233K (the values of results-collect6.tsv).
- The letter road grows with the turns, with or without merge. The growth is the letter itself (one post and one answer each turn): on 232 the empty-Probe letter goes 116804 KiB (100), 117072 (1000), 183824 (10000), 294516 (20000); on 233K 101468, 101240, 155452, 267324.
- Not a straight line: from 1000 to 10000 the control grows 66752 KiB (about 7.4 KiB per turn on 232), from 10000 to 20000 it grows 110692 KiB (about 11.1 KiB per turn). The increment per turn is larger at 20000 than at 10000; this is not twice the growth of the first step.
- The price of the letter itself (the empty-Probe letter against the turns-only control, both on the same tool): at 10000 turns about 180 MB on 232 and 152 MB on 233K of the letter road, against 3 to 4 MB compiled.

Interpreted: letter per turn (BookDriver posts one letter each turn, the Probe answers). Compiled: BookDriver\start compiled, turns in the program's own sys.endturn().
