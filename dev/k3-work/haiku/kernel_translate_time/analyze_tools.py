# analyze_tools.py (haiku, 23 December 2026, for opus): the three seed tools A, B, C translating the kernel of 06613c4ca, three rounds in
# turn (A B C A B C A B C), from a timing file of time_tools.sh. Per tool: the user seconds, elapsed seconds and the peak resident
# memory of each round, then the minimum and the median over the rounds, and the exit codes. Usage:
#   python -I -B analyze_tools.py <timing file>   -> prints the table and writes <timing file without .txt>_result.txt
import io
import re
import statistics
import sys

path = sys.argv[1]
runs = {"A": [], "B": [], "C": []}
for line in io.open(path, encoding="utf-8"):
    m = re.match(r"round (\d+) tool (\S+) user_elapsed_maxrss (\S+) (\S+) (\S+) rc (\d+)", line.strip())
    if not m:
        continue
    rnd, tool, user, elapsed, maxrss, rc = m.groups()
    runs[tool].append((int(rnd), float(user), float(elapsed), int(maxrss), int(rc)))

out = ["tool  rounds  user_s (per round)  min_user_s  median_user_s  elapsed_median_s  peak_MiB_median  exit_codes"]
for tool in ("A", "B", "C"):
    rows = runs[tool]
    if not rows:
        out.append("%s  no runs" % tool)
        continue
    users = [r[1] for r in rows]
    elapsed = [r[2] for r in rows]
    peaks = [r[3] / 1024.0 for r in rows]
    rcs = sorted(set(r[4] for r in rows))
    out.append("%s  %d  %s  %.2f  %.2f  %.2f  %.1f  %s" % (
        tool, len(rows), " ".join("%.2f" % u for u in users), min(users), statistics.median(users),
        statistics.median(elapsed), statistics.median(peaks), rcs))
if all(runs[t] for t in "ABC"):
    a = statistics.median([r[1] for r in runs["A"]])
    b = statistics.median([r[1] for r in runs["B"]])
    c = statistics.median([r[1] for r in runs["C"]])
    out.append("ratio of medians user time: B/A = %.3f, C/A = %.3f, C/B = %.3f" % (b / a, c / a, c / b))
text = "\n".join(out)
print(text)
io.open(path[:-4] + "_result.txt", "w", encoding="utf-8", newline="\n").write(text + "\n")
