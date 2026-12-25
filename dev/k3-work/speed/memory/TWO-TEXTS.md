# The two texts a translation reads besides its sources (speed, 25 December; tool of 211, in204c; no code)

`texts.py`, `texts.sh`. One loaded hour: 57.6 s user (a quiet one is about 23.5: the last column is scaled by that, my guess).

| step | loaded | quiet, scaled | arena MB |
| --- | ---: | ---: | ---: |
| lmx.lmx, the tool's own graph, at its start (Reader 4 679 061 bytes 2.5 s, then Builder) | 3.7 s | 1.5 s | 132 |
| the sources, 5 100 819 bytes, Reader alone | 2.7 s | 1.1 s | 127 |
| the walk's L1 as text read back, 3 988 799 bytes «Stub: …», Reader alone | 1.9 s | 0.8 s | 113 |
| Builder for the whole reads (7 calls) | 1.5 s | 0.6 s | 3 |
| writing lmx.lmx of the product (Writer) | 4.5 s | 1.8 s | 2 |
| L1Unit printing C from the L1 graph | 4.9 s | 2.0 s | 0 |

**The L1 text.** Reading it back costs about 2.3 loaded seconds with its share of Builder (0.9 quiet, 4 %) and 113 MB.
Writing it is not a step of its own: the walk writes into a text as it goes (`LowerOut` is not among the first twenty by
own samples, so under 1 %). **What the printers of C ask of the graph they get:** the name of a cell (`L1Graph cell_name`,
105 sites), the TYPE of a value (97), a cell by its place and the count of cells (162), the system TYPEs, pointer depth,
the disabled mark. **No position in the source and no comment** (the matches of «position» in l1_headers are places of
its own stack). So nothing they need is in the text and not in cells; to hand cells over, the walk would have to build
Structures where it now writes text, which is its every writing place: not a small change.

## Memory: what holds the peak, and does the printer look back (count only; fable_pc's question)

**The peak (379 MB, tool 213) is the three readings:** arena bytes asked by the Reader per whole document: lmx.lmx
132 MB, the sources 127 MB, the walk's L1 text 113 MB (372 together; an arena gives no single record back).

**The printer looks back.** `L1Unit write` walks the methods' graph four times (the methods' heads for prototypes, the
tables of the methods, the function bodies, the native thunks) and every function body is printed with
`unit_declarations := declarations`, the whole declarations graph (also the TLS registry and the receivers' texts). So
the declarations (the small text) stay whole; the methods (the 3.99 MB text, nearly all of the 113 MB) could be read in
pieces only if the heads were kept from a first reading (an arena of their own for a piece, given back after it), or
read twice. Within one method's body nothing asks another method's body.
