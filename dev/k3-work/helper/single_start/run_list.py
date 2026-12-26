#!/usr/bin/env python3
"""run_list.py (helper, 26 December 2026): the driver of the cases of the tool (DESIGN.md part B; opus's conditions of 26 December).

LISTFILE: one case per line, NAME TAB recipe TAB sources folder TAB program TAB product folder. Empty lines and lines that begin with #
are skipped.
TOOL: the tool of the kernel. The list road starts it once with the whole list; the single road starts it once per case.
SECONDS: the limit of one case: 900, as the acceptance gives a translation (acceptance_by_tool_wsl.sh, `timeout 900`); 0 = none.
PLACES: how many cases run at once (single road), or how many forked cases the tool keeps at once (list road). Default 2.
LMX_CASE_START=list|single. Default: list on POSIX, single elsewhere. The list road is POSIX only.
On POSIX the memory limit of one start is the acceptance's (`ulimit -v 1212 MiB`), and the run goes in the folder it is started from.

The words of each case (its stdout and stderr together) go to NAME.words beside its product folder, never into the stream. The stream
has one line per case, in the order the cases end:   case NAME exit N SECONDS
A case killed by a signal ends with exit 128+signal; by the limit of time, 124.

MEASURE, printed to stderr when the run ends: the wall time of the run; the peak of the sum of PSS over every process below this driver
(the tools and their forked children; PSS divides a shared page among the processes that hold it); the largest fall of MemAvailable
below its value at the start; and Private_Dirty of each child at its last sample, as min, median and max. A child is a tool of the
single road (depth 1) or a forked case of the list road (depth 2, under the tool). The processes are sampled every 0.2 s.

Exit (opus, 26 December): 0 when every case ran to its end, whatever its code (a refusal is an answer; the codes are in the stream); 1 when a
case was ended by the limit (124) or by a signal (128 and up), or the driver failed; 2 when the arguments, the list or the road cannot be used.
"""
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

LIMIT_KB = 1212 * 1024
POSIX = os.name == "posix"
INTERVAL = 0.2


def read_cases(path):
    cases = []
    with open(path, encoding="utf-8") as listing:
        for number, line in enumerate(listing, 1):
            line = line.rstrip("\r\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            fields = line.split("\t")
            if len(fields) != 5:
                raise ValueError("line %d: five fields are needed (name, recipe, sources, program, product), found %d" % (number, len(fields)))
            cases.append(fields)
    return cases


def run_one(tool, name, recipe, sources, program, product, seconds):
    """One case: one start of the tool, its words in NAME.words beside the product folder. Returns (exit code, seconds)."""
    os.makedirs(product, exist_ok=True)
    words_path = os.path.join(os.path.dirname(os.path.normpath(product)), name + ".words")
    argv = [tool, recipe, sources, program, product]
    if POSIX:
        argv = ["sh", "-c", 'ulimit -v %d && exec "$0" "$@"' % LIMIT_KB] + argv
    started = time.monotonic()
    with open(words_path, "wb") as words:
        proc = subprocess.Popen(argv, stdout=words, stderr=subprocess.STDOUT)
        try:
            code = proc.wait(timeout=seconds if seconds > 0 else None)
            if code < 0:
                code = 128 - code
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
            code = 124
    return code, time.monotonic() - started


def run_single(cases, tool, seconds, places):
    worst = 0
    with ThreadPoolExecutor(max_workers=places) as pool:
        jobs = {pool.submit(run_one, tool, name, recipe, sources, program, product, seconds): name
                for name, recipe, sources, program, product in cases}
        for job in as_completed(jobs):
            code, took = job.result()
            print("case %s exit %d %.2f" % (jobs[job], code, took), flush=True)
            # opus, 26 December: a refusal is an answer, so only the limit (124) or a signal (128 and up) makes the run fail
            if code == 124 or code > 128:
                worst = 1
    return worst


def run_list_road(tool, listfile, seconds, places):
    """One start of the tool with the list: argument 1 the list file, 2 the seconds of a case, 3 the places."""
    for name, recipe, sources, program, product in read_cases(listfile):
        os.makedirs(product, exist_ok=True)
    argv = [tool, listfile, str(seconds), str(places)]
    if POSIX:
        argv = ["sh", "-c", 'ulimit -v %d && exec "$0" "$@"' % LIMIT_KB] + argv
    proc = subprocess.Popen(argv)
    code = proc.wait()
    return 0 if code == 0 else 1


def meminfo_kb(field):
    try:
        with open("/proc/meminfo", encoding="ascii", errors="replace") as info:
            for line in info:
                if line.startswith(field + ":"):
                    return int(line.split()[1])
    except OSError:
        pass
    return 0


def process_children():
    """Every process's children, from /proc: parent pid -> [child pids]."""
    kids = {}
    for entry in os.listdir("/proc"):
        if not entry.isdigit():
            continue
        try:
            with open("/proc/%s/stat" % entry, encoding="ascii", errors="replace") as stat:
                text = stat.read()
        except OSError:
            continue
        ppid = int(text.rsplit(")", 1)[1].split()[1])
        kids.setdefault(ppid, []).append(int(entry))
    return kids


def smaps_kb(pid, field):
    """A field of a process's smaps_rollup in KiB: None where the process has gone, 0 where the field is absent."""
    try:
        with open("/proc/%d/smaps_rollup" % pid, encoding="ascii", errors="replace") as rollup:
            for line in rollup:
                if line.startswith(field + ":"):
                    return int(line.split()[1])
    except OSError:
        return None
    return 0


class Tree:
    """Samples the processes below the driver every INTERVAL seconds (see the docstring)."""

    def __init__(self, root):
        self.root = root
        self.start_avail = meminfo_kb("MemAvailable")
        self.min_avail = self.start_avail
        self.peak_pss = 0
        self.last = {}
        self.stopped = False

    def sample(self):
        kids = process_children()
        below = []
        frontier = [(self.root, 0)]
        while frontier:
            pid, depth = frontier.pop()
            for child in kids.get(pid, []):
                below.append((child, depth + 1))
                frontier.append((child, depth + 1))
        total = 0
        for pid, depth in below:
            pss = smaps_kb(pid, "Pss")
            private = smaps_kb(pid, "Private_Dirty")
            if pss is None or private is None:
                continue
            total += pss
            self.last[pid] = (depth, private)
        self.peak_pss = max(self.peak_pss, total)
        avail = meminfo_kb("MemAvailable")
        if avail:
            self.min_avail = min(self.min_avail, avail)

    def run(self):
        while not self.stopped:
            self.sample()
            time.sleep(INTERVAL)


def measured(road, places, body):
    """Runs body() and prints the measure of the run to stderr."""
    tree = Tree(os.getpid())
    watcher = threading.Thread(target=tree.run, daemon=True)
    watcher.start()
    started = time.monotonic()
    result = body()
    wall = time.monotonic() - started
    tree.stopped = True
    watcher.join(timeout=5)
    depth = 2 if road == "list" else 1
    values = sorted(private for level, private in tree.last.values() if level == depth)
    if values:
        children = "%d; Private_Dirty at their end, MiB: min %.1f, median %.1f, max %.1f" % (
            len(values), values[0] / 1024.0, values[len(values) // 2] / 1024.0, values[-1] / 1024.0)
    else:
        children = "0"
    sys.stderr.write("measure: road %s, places %d, wall %.2f s; peak PSS of the processes below the driver %.1f MiB; "
                     "MemAvailable fell at most %.1f MiB; children %s\n"
                     % (road, places, wall, tree.peak_pss / 1024.0, (tree.start_avail - tree.min_avail) / 1024.0, children))
    return result


def main(argv):
    if len(argv) < 2:
        print("usage: python3 run_list.py LISTFILE TOOL [SECONDS=900] [PLACES=2]")
        return 2
    listfile, tool = argv[0], argv[1]
    try:
        seconds = int(argv[2]) if len(argv) > 2 else 900
        places = int(argv[3]) if len(argv) > 3 else 2
    except ValueError:
        print("SECONDS and PLACES are whole numbers")
        return 2
    if places < 1 or seconds < 0:
        print("PLACES is at least 1 and SECONDS is 0 or more")
        return 2
    road = os.environ.get("LMX_CASE_START", "list" if POSIX else "single")
    if road == "list":
        if not POSIX:
            print("the list road is POSIX only: use LMX_CASE_START=single", file=sys.stderr)
            return 2
        try:
            read_cases(listfile)
        except (OSError, ValueError) as problem:
            print("the list cannot be read: %s" % problem, file=sys.stderr)
            return 2
        return measured("list", places, lambda: run_list_road(tool, listfile, seconds, places))
    if road != "single":
        print("LMX_CASE_START is list or single, not %r" % road, file=sys.stderr)
        return 2
    try:
        cases = read_cases(listfile)
    except (OSError, ValueError) as problem:
        print("the list cannot be read: %s" % problem, file=sys.stderr)
        return 2
    return measured("single", places, lambda: run_single(cases, tool, seconds, places))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
