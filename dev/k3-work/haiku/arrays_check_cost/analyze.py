# analyze.py (haiku, 23 December 2026): the median user time of each size of the array assignment, with and without the length check,
# from a timing file of time_measure.sh; the share of the check in per cent of the iteration without the check. Usage:
#   python -I -B analyze.py <timing file>   -> prints the table and writes <timing file without .txt>_result.txt beside it
import io
import re
import statistics
import sys

path = sys.argv[1]
rows = {}
for line in io.open(path, encoding="utf-8"):
    m = re.match(r"round (\d+) (\S+) user_elapsed (\S+) (\S+) rc (\d+)", line.strip())
    if not m:
        continue
    rnd, name, user, elapsed, rc = m.groups()
    rows.setdefault(name, []).append((float(user), float(elapsed), int(rc)))

lines = [
    "size  nocheck_user_median_s  check_user_median_s  diff_s  check_share_percent  nocheck_ns_per_iteration  check_ns_per_iteration  min_user_s  rounds_nocheck_check  all_rc_zero",
]
for n in (1, 2, 4, 16, 256):
    a = rows.get("m_%03d_nocheck" % n, [])
    b = rows.get("m_%03d_check" % n, [])
    if not a or not b:
        lines.append("%d missing" % n)
        continue
    ua = [x[0] for x in a]
    ub = [x[0] for x in b]
    ma = statistics.median(ua)
    mb = statistics.median(ub)
    share = (mb - ma) / ma * 100.0
    zero = all(x[2] == 0 for x in a + b)
    lines.append(
        "%d  %.2f  %.2f  %.2f  %.1f  %.0f  %.0f  %.2f  %d/%d  %s"
        % (n, ma, mb, mb - ma, share, ma * 1000.0, mb * 1000.0, min(ua + ub), len(ua), len(ub), zero)
    )
text = "\n".join(lines)
print(text)
io.open(path[:-4] + "_result.txt", "w", encoding="utf-8", newline="\n").write(text + "\n")
