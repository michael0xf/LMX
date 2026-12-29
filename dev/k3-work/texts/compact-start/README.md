# compact-start: an ordinary program that copies, merges or joins starts compact again (231)

Cause: `arena\context\graph := 0` in tables.lm2 (slice 3) and checkpoint.lm2: a member named `graph` makes a method one that reaches the running graph (walk.lm2 reads_graph), and the copier calls it.
Mend: a mark of its own, `descriptor_stale`, in KernelContext. The judge is not touched.
`python3 apply.py KERNEL`, over the final 231 (C 6d93e9fdb2942216); lies together with examples/array-depth-assign (037b8c1f3).
Proven on macOS over the final 231 with examples/array-depth-assign (the tree of mac, C 4428bd932a7302d9, generations 3 and 4 equal): 58 of 58 rows where the kept descriptor is asked again
(memory, arrays, ownership, join, threads, merges, translation at run). One generation before it: merge_two 2 and bare_value_declared 7, whole -> compact, C 7916830 -> 5801532 and 7953960 -> 5826647 bytes.
The class of all 126 rows that had turned whole is asked by opus on Linux.
