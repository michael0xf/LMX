# An index over a pointer to one Structure is refused by words (mac-opus, 26 December 2026)

For kernel 225, over `../path-read`. Found by `cloud-sonnet-3`: `b[1]\x` for `b :@Body` was translated and its C did not build.

A pointer holds the address of one Structure; an Array of Structures holds the addresses of its instances, which do not lie side by side, so there is no next one to step to. The translator says «an index over a pointer to one Structure». `Struct[2]` by the name of a Structure (LMX_semantics, 12.1) is another form and is not touched. What `b[1]` might mean through a pointer is not ruled here.

Proved: two generations build with it, three rows. Not done: the generations by the usual script, neighbours.
