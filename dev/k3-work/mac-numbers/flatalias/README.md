# flatalias: `@[]T` over an Array of several axes, at the interpreter

mac-haiku's `f6_c234a` (`alias :@[]int @target`, `target :[2][2]int`): compiled, and refused by the interpreter («a place of this TYPE is not interpreted yet»). The place
asked for as many axes as the Array has; a place of one axis with no written count now takes the Array flat.

    python3 -B flatalias/apply.py TREE        (over release 228; interpreter.lm2)

Proved over 228 on macOS, 28 December, with `fifth/slice` and the two parts together: generations 2 = 3; 118 of 119 rows (8 own with `fifth`'s three, 4 `start:`, 27 with a slice, 80 with Arrays; five of them rerun after I had left the libraries folder out). The full table was not run.
