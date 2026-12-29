"""Linux child peak RSS, without the translator or the compiler."""
import resource
import subprocess
import sys

run = subprocess.run(["./lmx"], capture_output=True, text=True, timeout=600)
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
print(run.stdout, end="")
print(run.stderr, end="", file=sys.stderr)
print(f"status {run.returncode} rss {usage.ru_maxrss} cpu {usage.ru_utime+usage.ru_stime:.3f}")
if run.returncode or run.stderr:
    sys.exit(1)
_, lane, mode, limit = sys.argv[1].split("_")
n = int(limit)
letters = n if lane == "i" else 0
turns = 2*n+1 if lane == "i" else n
merged = n if mode == "merge" else 0
report = run.stdout.splitlines()
expected = [f"requests {n}", f"answers {n}"] if letters else [f"turns {n}"]
if report[:-1] != expected:
    sys.exit(f"wrong output, expected {expected}")
fields = report[-1].split()
if fields[::2] != ["ticks","asks","answers","run","merge","gc","peak","last"]:
    sys.exit("missing counters")
values = [int(word) for word in fields[1::2]]
if values[:5] != [turns,letters,letters,letters,merged]:
    sys.exit("wrong counts of boundaries, calls, replies, interpreter invocations or merges")
gc, peak, last = values[5:]
if not (max(1, merged) <= gc <= turns and 0 < last <= peak and usage.ru_maxrss):
    sys.exit("wrong collection count or memory measure")
