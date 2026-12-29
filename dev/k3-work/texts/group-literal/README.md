# group-literal (232): a group written in code as the source of `copy` and `merge`

`m :@ (merge(@Leaf, (value :int 2)))`: 52 places of the patterns and comparisons; `position :@ (copy((value :int 0)))`: one, the library of operations
(dev/k3-work/mac-finder/COPY-OF-GROUP.tsv). Both roads refuse them in 231.

Rule (fable_pc, 29 December 2026, from the author's words of 24 and 25 December, «это только кадр», and the guide :673):
1. A group written in code as an expression is computed at EVERY run: by the written text a Structure of the frame is made, with records of its own. The text in the graph does not change. A computed
   field (`value :int n + 1`) is computed at that run, and its value stands in the record of the new Structure.
2. `copy` stays shallow and `merge` deep; their source is the Structure just made, so two runs of `copy((value :int 0))` give two Structures with two records.
3. It lives as everything made in the frame does: it goes with the frame unless its address is published.
4. A written group handed to a pointer input gives the address of the graph's record today (walk.lm2, «a written group for a pointer input is data»): a saving that is lawful only where no difference
   can be seen (every field constant, the receiver neither writes through the pointer nor keeps it). Not changed in 232; the count of the places where it can be seen is asked of mac-finder.

Judge: two runs in a loop give two addresses and two records; `sys.toLmx` of the method prints the text as it was after the run; a computed field in two Threads does not interfere; the 53 places
green on both roads. The sentence for the book is written by fable_pc when the part is green.
State: the rule and three programs; no code yet.
