# The making of a Structure (29 December, over the 234 stack)

`apply.py`: in `Records arena_description_parent_count create` the header of a Structure is written straight (its TYPE's size and alignment are checked at the top of the method already), and the TYPE `characters` is asked once. The same records, the same bytes.
Start of the kernel, both builds' C compiled by `gcc -O1 -w -D_GNU_SOURCE -pthread` (the binaries the generations leave, and other tables such as sonnet's 13 071 M, are other builds: not comparable), three runs in turn (`start.sh`): 234 stack 5 919 M instructions → 5 835 M: **−83 M (−1.4 %)**. Generations equal; data_rows and callback pass (not the whole table).
What is left of the ~1 G under `create` (sonnet's profile of a "rest" run): the allocator itself (~160 instructions a call of its own, 2.7 M calls) and the storage of the cells — helper's line profile (create/LINES.md) to follow.
