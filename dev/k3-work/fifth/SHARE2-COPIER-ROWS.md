# Share 2: the copier takes the rows with the graph — first step (fifth, 24 December; read only, over join200; finder: NATIVE-ROWS-COPY.md)

**What holds a row's method today.** The arena's native table: the Structure's address → a record {row number}
(graph_transfer.lm2 `kept`, native_rows.lm2:201-221). Finding it is by address, not a scan (tables.lm2:47-70).

**Who binds anew in a made Thread.** stub.lm2:380 (`begin`): `NativeRows\…\bound(arena root …)`. That IS a scan: the root's cells for the modules
(native_rows.lm2:60-91, 119-130), and for each row a linear loop over the module names (:150-160). stub.lm2:212 binds the kernel's at the reading of its text.

**What the copier already does.** For every copied Structure, `carried` (graph_transfer.lm2:500, :543) gives the copy the same row number —
EXCEPT where `takes & 1` (native_rows.lm2:181-199): «the code of a method that reads the graph reads it by the places of the program's root, and the
copy stands elsewhere», so the copy gets no row and is walked.

**What would change (proposal, not tried).** That reason ended with share 1: such a method is handed its OWNER and reaches places up by `parent` and down
by cells. So the copier may carry the bit-1 rows too, the hidden actual being the copy's owner (read at the call). Then a made Thread's graph
has its rows by copying, and `bound` over the copied root is not needed for what was copied.

**What must be true first, not yet checked.**
1. A climb that leaves the copy: the copied code's path above the copied part reads a root that lacks those cells. Kernel paths are the large case
   (a product's compiled code climbs to the root for a kernel owner): the hole's rule (kernel paths from the kernel's base) is for sys.translate only.
2. A copy that drops or reorders cells would break the indices down.
3. How much of the made Thread's start is `bound` and how much is the copy — speed's measure («70 %» is opus's figure; I have not seen the breakdown).

**Next, if the order stands:** the count of copied bit-1 rows and of their paths that climb above the copied part; then the change in `carried` with a case:
a bit-1 method copied into a made Thread, run there natively, reading its own owner's place.

## Tried: PUT ASIDE (24 December). The exception does not fall away
- With the bit-1 exception removed: 50 thread/post/ownership cases PASS, but a case of post_native_made's shape aborts (exit 134, three runs of three):
  «the graph holds a skipped position where a value is read». The copied `through` (bit 1) now runs native, calls `peek`, which reads a place of the
  MAKER's root that the copy does not hold. Walked, the same is a refusal by words. Without the letter to `through` the case passes.
  (post_native_made itself passed with the change; why it does not abort too is not explained.)
- So bit 1 may be carried only where the method's paths, and its callees', stay inside the copied part, or where an absent cell read by machine code is
  a refusal by words. Neither is a few lines.
- No case showing a bit-1 copy run native was found: a read of an own place, bare or by path, gives `takes` 3 (the hidden place, bit 2), which the call
  by row refuses anyway.
