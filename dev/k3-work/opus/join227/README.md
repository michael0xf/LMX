# The release candidate of 227

`join227.patch` is the difference from `d52cb02c7` (kernel 226): the kernel, its tests and programs, the number library and the two vendored C files it uses. `acceptance_cases.tsv` is the table that is run over it (2615 rows).

To stand on it, in a clean export of `d52cb02c7`: `patch -p1 --binary < join227.patch`.

It is the base for the shares of 228; the tool that is released stays 226 until 227 is published. When it is, this folder is removed and its commit is the base.

Renewed on 27 December, 14:35: mac-opus's owner-record, bare-local, store-name and graph-field are taken out (they made the translation of Mix 78 % dearer; they come first in 228). A share made over the first patch of this folder (`0d2f0eff4`) touches these eight files with care: calls, interpreter, layout, message, names, thread, unit, walk.
