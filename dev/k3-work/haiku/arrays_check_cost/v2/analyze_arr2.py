# analyze_arr2.py (haiku, 23 December 2026): the costs of the array assignment from the timing file of time_arr2.sh, per round (the start,
# the empty loop, and the assignment with and without the check of the lengths of the same round), then the minimum and the median over the
# five rounds. Usage: python -I -B analyze_arr2.py <timing file>   -> prints the table and writes <timing file without .txt>_result.txt
import io
import re
import statistics
import sys

path = sys.argv[1]
times = {}
rcs = {}
for line in io.open(path, encoding="utf-8"):
    m = re.match(r"round (\d+) (\S+) user_elapsed (\S+) (\S+) rc (\d+)", line.strip())
    if not m:
        continue
    rnd, name, user, elapsed, rc = m.groups()
    times.setdefault(int(rnd), {})[name] = float(user)
    rcs.setdefault(name, set()).add(int(rc))

N_SMALL = 50000000
N_256 = 5000000
rounds = sorted(times)
out = []
out.append("start_user_s = user time of arr2_start (no loop); empty_loop = the loop alone (N = 50000000)")
out.append("per round: bare = (nocheck - start)/N - empty_per_iter ; check = (check - nocheck)/N ; all in ns per iteration")
out.append("size  N  start_s(min/med)  empty_ns_iter(min/med)  nocheck_ns_iter(min/med)  check_ns(min/med)  bare_ns(min/med)  check_pct_of_bare(min/med)  check_pct_of_iter(min/med)  rc_nocheck_check")
for n in (1, 2, 4, 16, 256):
    N = N_256 if n == 256 else N_SMALL
    s_list, e_list, a_list, c_list, bare_list, chk_list, pb_list, pi_list = [], [], [], [], [], [], [], []
    for r in rounds:
        t = times[r]
        need = ["arr2_start", "arr2_empty_loop", "arr2_%03d_nocheck" % n, "arr2_%03d_check" % n]
        if not all(k in t for k in need):
            continue
        S = t["arr2_start"]
        E_it = (t["arr2_empty_loop"] - S) / N_SMALL * 1e9
        A_it = (t["arr2_%03d_nocheck" % n] - S) / N
        C_it = (t["arr2_%03d_check" % n] - S) / N
        A_ns = A_it * 1e9
        bare = A_ns - E_it
        chk = (C_it - A_it) * 1e9
        s_list.append(S)
        e_list.append(E_it)
        a_list.append(A_ns)
        c_list.append(chk)
        bare_list.append(bare)
        pb_list.append(chk / bare * 100.0 if bare > 0 else float("nan"))
        pi_list.append(chk / A_ns * 100.0)
    if not s_list:
        out.append("%d  missing" % n)
        continue

    def mm(xs):
        return "%.2f/%.2f" % (min(xs), statistics.median(xs))

    rc_txt = "%s/%s" % (sorted(rcs.get("arr2_%03d_nocheck" % n, [])), sorted(rcs.get("arr2_%03d_check" % n, [])))
    out.append("%d  %d  %s  %s  %s  %s  %s  %s  %s  %s" % (
        n, N, mm(s_list), mm(e_list), mm(a_list), mm(c_list), mm(bare_list), mm(pb_list), mm(pi_list), rc_txt))
text = "\n".join(out)
print(text)
io.open(path[:-4] + "_result.txt", "w", encoding="utf-8", newline="\n").write(text + "\n")
