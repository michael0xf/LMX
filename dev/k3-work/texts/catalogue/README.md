# The rows of the catalogue from the tool (plan 20; texts, 24 December 2026; over 4044b9aca)

`catalogue: "lmx.rows"` in a recipe: the tool writes the rows of the catalogue beside the product, from the walk that writes the C. WITH NO SUCH LINE NOTHING RUNS and nothing is written. The C and the text of the product are the same with the line and without.

- **What the rows are**: head of `kernel/catalogue.lm2`. `S`, `F`, `D`, `N`: the files and their cells, each file read by itself, as the producer of the service reads it. `Q`, `C`, `B`, `R`: the methods that the walk reached, the calls, the names it resolved, the count.
- **A program's rows are its own.** Where the kernel's C is taken ready (kernel/splice.lm2), its methods are not walked: a call into the kernel is a row `T` with the method's path. `catalogue: "lmx.rows" whole` has everything walked: the kernel's own catalogue is asked so.
- **One source of the rows**: tests/catalogue_rows.lm2 and catalogue_calls.lm2, the producers of tools/lmx_dev/catalogue.py, call the same module and hold no copy. `make.py KERNEL3FOLDER` lays it all.
- **A fault of old, mended here**: a name that shares its TYPE with others (`@KernelLmx: a b`) was given a place counted from another list, a number by chance, other at each run. catalogue.py drops those above 2^31, and the smaller ones stood in the database (`made` of Admission: 66763800). Now none is written.

## Compared (macOS)

The kernel whole, 107 files: the database filled by catalogue.py's own `parse` and `parse_walk` from `lmx.rows` and from the two producers over the same tree: file 107, node 432607, walk 1, method 2277, call 17038, binding 26199, every table the same row by row; the rows of the files byte for byte.
Against the producers of main as they were: all the same but `binding`, by the fault above.

| | without the line | with it |
| --- | --- | --- |
| a program, the short way | 1.17 s | 1.15 s, 4 KB |
| a program, the long way | 10.8 s | 11.8 s, 22 MB, for the kernel's files are among its sources |
| the kernel whole | | 23 s for C, text and rows (one producer of the two, the calls, takes 18 s by itself) |

## Left

- catalogue.py reads the producers and not yet `lmx.rows`: a reader of that file, one database an application, is Python and small.
- The database made by the product itself: SQLite by `sources:`, to be measured (SECOND-SLICE.md).
