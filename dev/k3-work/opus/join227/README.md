# The joint tree of 227, before its release

`join227.patch` is the difference from `d52cb02c7` (kernel 226): the kernel, its tests and programs, the number library and the two vendored C files it uses. `acceptance_cases.tsv` is the table that is run over it (2669 rows).

To stand on it, in a clean export of `d52cb02c7`: `patch -p1 --binary < join227.patch`.

It is a base for the shares of 228, not a kernel to work with: the tool that is released stays 226. One thing in it is known to be wrong and is being mended by mac-opus: a refused method can make the translator repeat its pass without end (`left` in `kernel/unit.lm2`). When 227 is out, this folder is removed and its commit is the base.
