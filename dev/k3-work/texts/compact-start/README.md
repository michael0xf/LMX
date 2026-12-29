# compact-start: an ordinary program that copies, merges or joins starts compact again (231)

Cause: `arena\context\graph := 0` in tables.lm2 (slice 3) and checkpoint.lm2: a member named `graph` makes a method one that reaches the running graph (walk.lm2 reads_graph), and the copier calls it.
Mend: a mark of its own, `descriptor_stale`, in KernelContext. The judge is not touched.
`python3 apply.py KERNEL`, over the final 231 (C 6d93e9fdb2942216); lies together with examples/array-depth-assign (037b8c1f3).
One generation, macOS: merge_two whole -> compact, exit 2 as asked, C 7916830 -> 5801532 bytes. Three generations and 193 programs are being asked.
