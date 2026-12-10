import pathlib
import sys

which = sys.argv[1]

def swap(text, old, new):
    assert text.count(old) == 1, (which, old[:100], text.count(old))
    return text.replace(old, new)

K = "lmx-dev/kernel-draft/kernel/"
if which == "r1":
    # P3 names no method for a default
    p = pathlib.Path(K + "binding.lm2")
    t = p.read_bytes().decode("utf-8")
    t = swap(t, "            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame\n            @lmx: frame (cast: (@lmx) \\slot)\n            if: frame = 0 || length(frame) < 2U\n                return: 0\n", "            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame\n                return: 0\n            return: 0\n            @lmx: frame (cast: (@lmx) \\slot)\n            if: frame = 0 || length(frame) < 2U\n                return: 0\n") if False else t
    t = swap(t, "        referred:\n            @KernelArena: arena walk\\arena\n", "        referred:\n            return: 0\n            @KernelArena: arena walk\\arena\n")
    p.write_bytes(t.encode("utf-8"))
elif which == "r2":
    # the function of defaults is called without the context
    p = pathlib.Path(K + "lower_ref.lm2")
    t = p.read_bytes().decode("utf-8")
    t = swap(t, "                    if: unit\\owners[at]\\context_init = 0\n                        return: 0\n", "                    if: unit\\owners[at]\\context_init = 0 || unit\\owners[at]\\context_init != 0\n                        return: 0\n")
    p.write_bytes(t.encode("utf-8"))
elif which == "r3":
    # the groups of the references are never written
    p = pathlib.Path(K + "lower_ref.lm2")
    t = p.read_bytes().decode("utf-8")
    t = swap(t, "            while: unit\\reference_done < unit\\reference_count\n                size_t: place unit\\reference_done\n", "            while: unit\\reference_done < 0U\n                size_t: place unit\\reference_done\n")
    p.write_bytes(t.encode("utf-8"))
elif which == "r4":
    # a variable of a function pointer type cannot be called
    p = pathlib.Path(K + "binding.lm2")
    t = p.read_bytes().decode("utf-8")
    t = swap(t, "            if: walk\\shape = Binding\\shapes\\record && pointer_record() != 0\n                return: 0\n", "")
    p.write_bytes(t.encode("utf-8"))
elif which == "r5":
    # fnptr items name no TYPE
    p = pathlib.Path(K + "binding.lm2")
    t = p.read_bytes().decode("utf-8")
    t = swap(t, "(Names\\arena_slot\\lookup(arena cells + c) = item || Names\\arena_slot\\lookup(arena cells + c) = pointer_item) && Records", "(Names\\arena_slot\\lookup(arena cells + c) = item) && Records")
    p.write_bytes(t.encode("utf-8"))
else:
    raise SystemExit("unknown mutation " + which)
print("mutated:", which)
