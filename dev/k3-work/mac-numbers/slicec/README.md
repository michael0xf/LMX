# slicec: the compiled half of the bracket slice

Beside fifth's interpreter half and clipping (`dev/k3-work/fifth/slice`), which is laid first.

    python3 -B ../fifth/slice/apply_slice.py TREE/lmx-dev/kernel-3/kernel
    python3 -B slicec/apply.py TREE            (over release 228; walk.lm2, arrays.lm2)

- A step of zero is the failure `SequenceStep` of the statement: the handler that takes it, else the method's own `throws:`; where neither is written, the library ends the
  program by words, as before.
- A store into a slice of an Array of one axis held by its name: `:=` of a scalar fills, of an Array takes exactly the selected count; `.:` also takes one element; the source
  is copied before the first write.

**Not written:** a slice of several axes, a written list or a slice as the source, a store into a slice through a path or a pointer.

Proved over 228 on macOS, 28 December, with `fifth/slice` and the two parts together: generations 2 = 3; 118 of 119 rows (8 own with `fifth`'s three, 4 `start:`, 27 with a slice, 80 with Arrays; five of them rerun after I had left the libraries folder out). The full table was not run.
The one red row is `copy_outside`: it expects an abort for `values[0:5]` of four elements, and `fifth`'s clipping (WALK-NOTES section 66) now gives the whole Array, exit 2. That row changes with `fifth`'s part.
