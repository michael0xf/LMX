# Program methods that take the graph, and their reads by «up k, down d» (haiku, 24 December 2026, for speed and Opus)

Order 0 of `dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md`, part 2: over the C of the finished acceptance.

- Source: the products `generations/acceptance/<case>/product/lmx.c` of the chain **join184** (`/tmp/k3-coder-fast-j184`): 535 cases with C
  (of 593 folders). The kernel is that of join184 (the program part only; the kernel's own groups are removed by name).
- Script: `count_graph_reads.py` in this folder (`python3 -B count_graph_reads.py KERNEL_DIR PRODUCTS_DIR`); full output: `result_j184.txt`.
- Program part: a C function whose group is not a kernel group (the 106 kernel groups are the CamelCase names of the files of
  `kernel/`, for example `walk.lm2` gives `Walk`). Libraries and family programs are in the program part.
- Takes the graph: the first input is `KernelLmx * lm0_graph`. Counted once per C name (the same method in several cases is one method).
- A read: a maximal chain of nested owner-index reads `l_Records_owner_index_…_<hash>(…)`; **d** is the number of read calls in the
  chain (casts and dereferences between them are skipped); **k** is the number of `parent` climbs found in the base of the chain.

## Result

| | count |
| --- | ---: |
| program methods taking `lm0_graph` (distinct C names) | 1138 |
| of them with at least one read | 540 |
| of them with at least one read from the root (`lm0_graph`) | 539 |
| reads from the root | 1506 |

Reads from the root, by up k and down d (k = 0 in every one: no `parent` climb is in the base of any of them):

| k (up) | d (down) | reads |
| ---: | ---: | ---: |
| 0 | 1 | 60 |
| 0 | 2 | 517 |
| 0 | 3 | 853 |
| 0 | 4 | 45 |
| 0 | 5 | 9 |
| 0 | 6 | 22 |
| | total | 1506 |

Reads from another base (a local value, not the root; k = 0 in each):

| base | reads |
| --- | ---: |
| `p` | 60 |
| `xs->storage` | 42 |
| `r` | 37 |
| `q` | 27 |
| `S` | 11 |
| `ys->storage` | 8 |
| `a`, `b`, `c`, `arr->storage`, `root` | 2, 1, 1, 1, 1 |

Total of the local-base reads: 191.

## Notes

- The number of distinct methods per group is in `result_j184.txt` (the largest: `TypesFamilyVL` 373, `IntFamily` 130, `DoubleFamily` 85).
- No `parent` climb is in any read of the program part: the climbs of the design (`lexical`, `parent`) are not written as reads here, so
  every root read is `k = 0`. If the climbs are written by another form, that form is not in these C files.
- A local base (`p`, `r`, `q`, `S`, `xs->storage`) is a read from a value the method holds; it is not a graph place reached from the root.
