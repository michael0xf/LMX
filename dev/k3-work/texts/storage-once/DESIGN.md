# The address of an Array's elements is read once (mac-opus, 26 December 2026)

For kernel 225, after `../field-read`, `../path-read`, `../pointer-index`. Read and approved by `opus`, 26 December; `speed` has it for the place where the two works meet. `apply.py` is the first form of it.

**What is slow.** `a[i]` is written `((T *)(a->storage))[i]`. A compiler of C reads `a->storage` again at each turn, because a call in the loop, or a store of a byte, may have changed it, and it does not vectorize. By the figures of `cloud-sonnet-3` (222, clang): the sieve 1.62 of C, 1.31 with the address read once, 0.99 with the count for `running` taken away too; the merge sort 1.81, 1.09, 0.94.

**What can change the address.** Only what moves the elements: `sys.resize`, `sys.reserve`, an assignment of a whole Array whose length may change, and any call that may do one of these to the same Array under another name. A place that holds the address of an Array (`a :@[]T`) can also be given another Array.

**The rule.** The translator writes a local `lm_sN := (cast: (@T) a\storage)` and uses it for `a[i]` where nothing between the two can move the elements:

1. A local Array of written extents, `buf :[1000]int`: once, after the Array is made. Its length cannot change.
2. An input or a local of any other Array: once before a loop, where the loop, with all loops inside it, holds no call of a method, no assignment of a whole Array, no store into the name `a` itself, and no store through a pointer to an Array or into a field that holds one (`p@ := …`, `S\xs := …`), for that may be this Array under another name (the condition of `opus`). A store of an element, `p[i] := v`, is no reason. A call of C (`c.name`) counts as a call. In doubt the text stays as it is.
3. Everywhere else the text stays as it is.

The question of case 2 is asked of the outermost loop first, so nested loops take the address once.

**Where it meets the count for `running`.** The call `Thread\work_to_int\again` stands in every loop today and gives a turn to nobody else's code in this Thread, so it does not move elements; but a compiler of C does not know that, and the local keeps the address over it. If `speed` writes loops in pieces, the address is read once before the pieces, not in each of them.

**What it must not break.** An element stored through the local is seen by the next read by any other name: it is the same memory. No `restrict` is promised: two inputs may be one Array.

**Rows.** The sieve and the merge sort as programs with their answers; one Array given under two names; a loop with `sys.resize` inside, whose text must stay as before; an Array assigned a longer one between two loops; a place `a :@[]T` given another Array inside the loop; nested loops.

**Measure.** The six pairs of `cloud-sonnet-3`, before and after, on one machine.

**State, 26 December, 18:40.** Case 2 is written and lies over the join of 224 (34ffc4039) after `../field-read`, `../path-read`, `../pointer-index`, which lie there as they were; case 1 is not written. Six rows of its own are right, with fifteen of the three parts, by the second generation over the join. In the loop that calls `sys.resize`, and in the one that gives the name another Array, no address is taken before it.

One run on a busy Mac, clang -O2, the answers the same: the merge sort 2.58 s before (over 223) and 1.56 (over the join), the sieve 2.55 and 2.30, the matrix 7.16 and 7.04, which is no gain: the part does not reach it. `m[i][j]` is one frame `var[]`, and the question `rests` does not take that for an index (found by `speed`, who adds it with rows in their own share; `rests` is not touched here until that share is out). In the sieve the outermost loop is not taken, for the TYPE of a local declared in the loop (`m :size_t p * p`) is not found from before it.

Not proved yet: the generations over the join (in the queue), the neighbours.
