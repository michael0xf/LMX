# Which part of its own graph the kernel binary reads, 21 December 2026 (coder)

The measure the lead asked for (the choice of the part goes to the author with these numbers).

**What ran.** The kernel of 60a8f5b6d: the seed's C (generation 2, 1,612,853 bytes, sha256 04fe598a8627…) with the text of
its graph beside it (2,226,387 bytes), translating the kernel's own sources. Under the probe it wrote the seed's C byte
for byte. Counted from the moment `Stub\start` returned (the graph loaded) to the end of R0.

**Read.** Of the **248,878 cells walked** from the program's graph (`GraphWalk` from `Thread\item_to_ref_lmx\program`):
**251** had their record or storage read, 137 of 123,061 Structures and 114 of 125,817 leaves. A class that builds them
needs 293 cells with their ancestors, 934 where every direct cell of a Structure read is built too. At the rate of the
whole graph's class that is about 15 to 50 KB of class against 12.7 MB (an estimate; that class was not written).
Names among the Structures read: `return`, `\`, `=`, `if`, `@`, `var@`, `:=`, `cast`, `sizeof`, `&&`, `!=`, …

**Read besides.** 821,984 objects in all, of 1,905,060 allocations while loading. By what stands at their start:
276,701 with no TYPE there (storages), 270,378 pointer records, 270,004 Structure records, 4,547 character arrays, 166
size records, 126 TYPE descriptions, 6 others, 56 allocations of walked cells. The three large groups in equal numbers
are, as I read them, the rows of the name relation (a row is a Structure record, its storage and a pointer to the next);
the readers seen are `Names\name_index_address\find` and `name_index_row_put_address`: the index from address to name is
built over every row of the arena. That an imprint of the read part needs no rows for cells it does not build is an
inference, not measured.

**Not measured.** The graph tool's run; any other input. Another program translated may read other cells.

**Method** (`task3-probe/`). The probe copy of the C closes pages after the start and notes the first fault of each
(`probe_harness.c`, `mk_probe.py`). Trapping every read (the exact mode) cost about 40 µs a read, too slow for a whole
run; a page for every allocation needs more than 6 GiB. So `d6_patch.py` gives a page of its own to the allocations
number k modulo 128, and only those pages are closed; 128 runs (`d7.sh`) cover every allocation once, and their counts
add (`d7_part.py`, `d7_union.py`; `d8_closure.py` counts the ancestors). About 680 pages a run could not be closed: each
was not mapped (checked by `msync`), pages of arenas released before the start. The walks of the runs agree cell by cell
(kind, size, order); four cells whose name is a Structure print pointer bytes that change from run to run.
The scripts name the folders of that run (the VM's `/tmp/k3-coder-*`, this session's scratch): they are its record.
