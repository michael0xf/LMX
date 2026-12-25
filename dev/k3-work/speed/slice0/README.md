# slice 0 of fifth's START-SHARE3-PLAN: which programs must start with the whole graph (speed, 25 December)

`count.py ACCEPTANCE_DIR TOOL_C out.tsv`, read from each product's own C (no kernel change). Run over 548 products of a
daily acceptance while it ran (tool of 10c3b39fc; `slice0.tsv`).

**391 own, 157 whole** by this first rule: a program's functions (names the tool's C has not) reach, by calls or by taking
an address, a function that reads the root below the product's `kernel_end`, or one of them calls translate,
fromLmx/toLmx, the interpreter, the Door, a letter by path, or makes a Thread.

Groups (they overlap): a program function reads a kernel place itself (b, c) 73; reaches a kernel function that reads it
22; calls translate 26, fromLmx/toLmx 74, the interpreter 9, the Door 5, a letter by path 0, makes a Thread 75.

**Not yet proven:** (d) tests in the kernel's tree and (e) packages are not told apart (a package's cells lie below
`kernel_end`, so a read of them counts as a kernel read); a call through a pointer out of a row is not followed; «own»
is not yet checked by running the cut product (helper's cut needs root steps counted from `kernel_end`, fifth's slice 1,
where the program reads its own places by the root).
