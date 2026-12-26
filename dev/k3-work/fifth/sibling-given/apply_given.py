# apply_given.py KERNEL_FOLDER (over the join of 224, 34ffc4039): what a method beside needs is handed up without the inputs that the very call gives it, by name or by
# position. `twice: return: read(item :int Source\next())` gives `read` its first input, the held declaration, and `read: step()` runs it: the need of `step` is not
# `twice`'s, and a read of it from the graph found no value (deferred_sibling, exit 134). The walk now asks `given`, the question the reads check asks of a call.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                        if: beside != 0 && Unit\\state_slot_to_int\\method(state beside) != 0
                            beside_at :size_t 0U
                            while: beside_at < beside_count && (cast: (@byte) beside_met[beside_at]) != (cast: (@byte) beside@)
                                beside_at := beside_at + 1U
                            if: beside_at >= beside_count && beside_count < beside_room
"""
new = """                        if: beside != 0 && Unit\\state_slot_to_int\\method(state beside) != 0
                            # what this call gives the neighbour, the neighbour reads from the call: its need of that is not handed up
                            gives :int 0
                            if: Printer\\arena_place\\field(arena here) = Printer\\field\\frame
                                kept_owner :@KernelLmx state\\reads_owner
                                state\\reads_owner := beside_of
                                gives := Walk\\state_node_name_to_int_reads\\given(state (cast: (@KernelLmx) beside@) wanted (cast: (@KernelLmx) here@))
                                state\\reads_owner := kept_owner
                            beside_at :size_t 0U
                            while: beside_at < beside_count && (cast: (@byte) beside_met[beside_at]) != (cast: (@byte) beside@)
                                beside_at := beside_at + 1U
                            if: gives = 0 && beside_at >= beside_count && beside_count < beside_room
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: a call's own inputs are not handed up from the neighbour")
