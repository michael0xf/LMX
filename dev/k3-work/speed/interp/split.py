# the start split by the FIRST kind of work met going up the stack. split.py SECONDS BINARY args...
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + "/start.py").read().split("part, own, pair, names, n =")[0]
exec(src)
KINDS = [("scanning bytes (Scan, Text, Reader at_*)", r"^(Scan_|Text_value|Reader_state_at_|Reader_state_run_limit|Reader_state_run_first)"),
         ("names (intern, bind, look-up)", r"^(Names_|NativeRows_)"),
         ("memory (arena, records, fill, copy)", r"^(Arena_|Records_|Memory_|RuntimeRecords_|Graph_arena_parent)"),
         ("operations (signs, precedence)", r"^(Operations_|Operand_|Fold_)"),
         ("the reader's lists and frames", r"^Reader_"),
         ("the builder", r"^Builder_"),
         ("other", r".")]
import collections
c = collections.Counter(); n = 0
for leaf, chain in zip(every, chains):
    f = [named(a) for a in [leaf] + chain]
    if not any(x.startswith("Stub_program_to_ref") or x.startswith("Stub_load") for x in f): continue
    n += 1
    first = next((x for x in f if x != "(library)"), "(library)")
    c[next(k for k, r in KINDS if re.search(r, first))] += 1
print("samples in the start", n)
for k, v in c.most_common(): print("%5.1f%% %s" % (100 * v / n, k))
