# calls of each function and its inclusive instructions from a callgrind file (--compress-strings=no). calls.py FILE
import sys, re, collections
calls = collections.Counter(); self_cost = collections.Counter(); edge = collections.Counter(); fn = None; target = None; pending = False
for line in open(sys.argv[1], errors="replace"):
    line = line.rstrip("\n")
    if line.startswith("fn="): fn = line[3:]
    elif line.startswith("cfn="): target = line[4:]
    elif line.startswith("calls="):
        calls[target] += int(line[6:].split()[0]); pending = True
    elif line and (line[0].isdigit() or line[0] in "+-*"):
        parts = line.split()
        cost = int(parts[1]) if len(parts) > 1 else 0
        if pending: edge[(fn, target)] += cost; pending = False
        else: self_cost[fn] += cost
def short(n): return re.sub(r"_[0-9a-f]{16}$", "", n)[2:] if n.startswith("l_") else n
incl = collections.Counter(self_cost)
# inclusive: self plus the calls it makes (recursion left out)
for (a, b), c in edge.items():
    if a != b: incl[a] += c
total = sum(self_cost.values())
print("total %.2f G" % (total / 1e9))
def find(s): return [n for n in calls if n and s in n]
print("-- calls / self M / inclusive M")
for s in ["Stub_load_graph", "Stub_program_to_ref_lmx_read", "L1Graph_arena_bytes_count_refusal_read", "Reader_arena_source_count_list_read", "Builder_arena_root_graph", "Builder_arena_root_from_graph", "NativeRows_arena_root_from_to", "Names_arena_slot_lookup", "Names_arena_address_lookup", "Printer_arena_place_field", "Names_arena_address_record_bind", "Names_arena_bytes_count_intern", "Names_name_index_text_find", "Arena_arena_count_alignment_allocate", "arena_bytes_count_find", "Records_", "Splice", "Modifiers", "GraphWalk_walk_address_met", "malloc", "memcpy", "strchr"]:
    for n in sorted(find(s), key=lambda n: -incl[n])[:3]:
        print("%12d %9.1f %10.1f  %s" % (calls[n], self_cost[n] / 1e6, incl[n] / 1e6, short(n)))
