# flatalias: `@[]T` over an Array of several axes, at the interpreter

mac-haiku's `f6_c234a` (`alias :@[]int @target`, `target :[2][2]int`): compiled, and refused by the interpreter («a place of this TYPE is not interpreted yet»). The place
asked for as many axes as the Array has; a place of one axis with no written count now takes the Array flat.

    python3 -B flatalias/apply.py TREE        (over release 228; interpreter.lm2)
