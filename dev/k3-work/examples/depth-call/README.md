# depth-call: `.(d)` before a call (DEPTH-AND-RECEIVER-NAMES-20261227, part 1, slice 1)

Base: 227 (7098bae00). `python3 -I apply.py KERNELFOLDER`. One method makes the call with `depth := (d)` as its last actual; both roads take it. A call written as a path (`Scale\\by(3)`) gets it in its last step.
Proven over 227: the seven programs of programs/ on both roads, equal generations, 46 of 47 neighbours. Not in this slice: a depth before a sign, an Array, a registered operator (refused as before).
An analysis that walks the graph does not look inside `.(d)`: a method used only under a depth, with hidden context inputs, was not tried.
