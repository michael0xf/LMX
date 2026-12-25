# share of samples with a method anywhere on the stack (inclusive). incl.py BINARY [args...]; the methods are in NAMES
import os, sys, re, bisect, subprocess
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + "/../sample.py").read().split("table = []")[0]
src = src.replace("child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)", "child = subprocess.Popen([binary] + sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)")
exec(src)
table = [(int(p[0], 16), re.sub(r"_[0-9a-f]{16}$", "", p[2])) for p in (l.split() for l in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()) if len(p) == 3 and p[1] in "tTwW"]
starts = [a for a, _ in table]
def named(a):
    at = bisect.bisect_right(starts, a) - 1
    return table[at][1] if at >= 0 and a < starts[-1] + 65536 else None
NAMES = ["Operations_arena_to_ref_sign_table", "Operations_arena_signs_count_to_ref_list", "Writer_arena_structure_to_int_refusal", "Writer_arena_list_to_int_quiet", "Names_arena_bytes_count_intern",
         ]
full = sorted(set(n for _, n in table))
count = dict.fromkeys(NAMES, 0)
for leaf, chain in zip(samples, stacks):
    frames = set((named(a) or "")[2:] for a in [leaf] + chain)
    for n in NAMES:
        if any(f.startswith(n[:40]) for f in frames):
            count[n] += 1
print("samples", len(samples))
for n in NAMES:
    print("%5.2f%%  %s" % (100 * count[n] / len(samples), n))
