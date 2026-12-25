# the time of a translation by what it is doing: each sample goes to the activity of the INNERMOST frame on its stack that
# names one; for each activity, who asks for it (the first frame above its outermost one). activity.py BINARY [args...]
import os, sys, re, bisect, collections, subprocess
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + "/../sample.py").read().split("table = []")[0]
src = src.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "child = subprocess.Popen([binary] + sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
exec(src)
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1] if at >= 0 and a < starts[-1] + 65536 else None
KINDS = [
    ("reading a text", r"^l_Reader_"),
    ("building a graph", r"^l_(Builder_arena_root|Builder_arena_structure|L1Graph_arena_bytes_count_refusal_read)"),
    ("finding a name", r"^l_Walk_(state_name_to_ref|state_holder_name|state_holder_at|state_holder_import|state_slot_name_to_ref|state_copy_source|state_into_to_int_find|state_to_int_find|state_container_limit|state_container_to_ref_index|arena_named_to_ref|state_level|state_container_name|state_index|state_places)|^l_Builder_arena_level"),
    ("admitting a value", r"^l_(Admission_|Walk_state_admission|Walk_state_actual|Walk_state_slot_to_int_piece_actual|Walk_state_bind|Conversion|CommonTable)"),
    ("typing an expression", r"^l_Walk_(state_type|state_view|state_slot_origin|state_slot_type|state_slot_kind|state_slot_limit|state_model|state_pointer|arena_type|state_node_slot_size|state_group_to|state_expression|state_slot_out)|^l_Types_"),
    ("writing text and C", r"^l_(LowerOut|L1Unit|L1Emit|L1Headers|L1Path|L1State|L1CName|L1Text|L1Receivers|Writer_|Splice_|Printer_state|NativeThunks|NativeRows|Catalogue)"),
    ("walking the code (the rest of Walk, Unit)", r"^l_(Walk_|Unit_|Translator_|Graph_|GraphWalk_|Printer_)"),
]
KINDS = [(k, re.compile(r)) for k, r in KINDS]
own = collections.Counter(); asker = collections.defaultdict(collections.Counter)
for leaf, chain in zip(samples, stacks):
    frames = [n for n in (named(a) for a in [leaf] + chain) if n]
    kind = None
    for i, f in enumerate(frames):
        kind = next((k for k, r in KINDS if r.search(f)), None)
        if kind:
            break
    if not kind:
        own["other"] += 1; continue
    own[kind] += 1
    r = dict(KINDS)[kind]
    asker[kind][(frames[i][2:][:56], frames[i + 1][2:][:56] if i + 1 < len(frames) else "-")] += 1
total = len(samples)
print("samples", total)
for k, c in own.most_common():
    print("%5.1f%%  %s" % (100 * c / total, k))
    for (entry, above), n in asker[k].most_common(6):
        print("         %5.1f%%  %s  <  %s" % (100 * n / total, entry, above))
