# An index over a pointer to one Structure is refused by words (mac-opus, 26 December 2026)

For kernel 225, over `../path-read`. Found by `cloud-sonnet-3`: `b[1]\x` for `b :@Body` was translated and its C did not build.

A pointer holds the address of one Structure; an Array of Structures holds the addresses of its instances, which do not lie side by side, so there is no next one to step to. The translator says «an index over a pointer to one Structure». `Struct[2]` by the name of a Structure (LMX_semantics, 12.1) is another form and is not touched. What `b[1]` might mean through a pointer is not ruled here.

Proved: three rows, and the generations together with `../path-read` (see there).

**Kernel 226: replaced by [`../index-entry`](../index-entry/README.md).** `b[1]` is entry 1 of the Structure; the rows pointer_index_field and pointer_index_value go out with the refusal.
