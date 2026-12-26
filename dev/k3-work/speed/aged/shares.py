# what one run is doing, each sample counted once, in this order: the print of a method's cells, a search of a name, what kind a cell is, the rest of the
# head lookup, everything else. shares.py SECONDS BINARY (stdin passed on)
import os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)) + "/../interp"
exec(open(here + "/start.py").read().split("part, own, pair, names, n =")[0].replace("here = os.path.dirname(os.path.abspath(__file__))", "here = %r" % here))
ORDER = [("the print of a method and its outer levels", ("Interpreter_arena_group_method_named_to", "Interpreter_arena_code_deep_named_sum")),
         ("a search of a name (outside the print)", ("Names_arena_slot_lookup",)),
         ("what kind a cell is", ("Printer_arena_place_field",)),
         ("the rest of the head lookup and gathering", ("Interpreter_state_group_method_to_ref", "Interpreter_state_group_method_code_head", "Interpreter_state_group_method_head")),
         ("reading files and the C library", ("(library)",))]
part, n = collections.Counter(), 0
for leaf, chain in zip(every, chains):
    f = [named(a) for a in [leaf] + chain]; n += 1
    part[next((k for k, p in ORDER if any(x.startswith(p) for x in (f if k != ORDER[4][0] else f[:1]))), "evaluation and everything else")] += 1
print("samples", n)
for k, c in part.most_common():
    print("%5.1f%% %s" % (100 * c / n, k))
