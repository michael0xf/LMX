# Kernel calls that leave a default out (24 December)

A default that is left out is read from the program's graph by a path, at every call; the caller then needs the pointer to that graph, and everybody above it; a method that is held by its address (Exchange `item_end turned`) is refused on the short way, 15. So 13 cases went red over 8355c3dd6 by three calls of writer.lm2.

`python3 -I left_out_c.py lmx.c` is THE check (opus): it reads the kernel's own C, as the generations give it, where nothing hides: the method, how many reads, the path of the input. It sees calls with NAMED actuals and calls with an operator inside an actual.
In the C of my full run (8355c3dd6 with 2b9778d65 and mac-sonnet's b645e6237): 85 reads; 194 methods take the pointer.

`python3 -I left_out.py lmx-dev/kernel-3/kernel [FOLDER with changed files…]` is the quick one, before anything is built: it reads the text and passes over a call whose actuals it cannot count. It names file and line, but its «0 calls» proves nothing.
