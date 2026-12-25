# walkroom (speed, 25 December): a graph walk starts with tables of 32 places, not 1024

`GraphWalk walk_address met`: the first table and list of the records met are 32 and 16 places and double as before.
There is a walk for each Structure written (213 k in a translation of the kernel), and each took and cleared 16 KB for
them. No table is shared, so no answer changes. Generations equal, C and lmx.lmx of in204b the same, 176 cases pass;
bytes asked for the two tables 3 588 MB -> 212 MB, all asked 6 352 -> 2 976 MB. Seconds under load say nothing.
