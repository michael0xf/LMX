# `p0 FILE bounds` of two Graph producers on the probe sources of the slice (the check of the ledger against the
# bytes of the source and against the tree): per probe the summary line of the base and of the candidate, and the
# count of the probes each producer accepts. Working tool of coder (2026-11-28).
#   python -I bounds_probes.py GRAPH_BASE GRAPH_CANDIDATE DIR [DIR ...]
import glob
import os
import re
import subprocess
import sys

SUMMARY = re.compile(r"^BOUNDS (?:rows (\d+) nested (\d+) empty (\d+) multiline (\d+) mix (\d+) failed (\d+)|.*)$")


def summary(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, "bounds"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    for line in done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n"):
        if line.startswith("BOUNDS"):
            return done.returncode, line
    return done.returncode, "no summary"


def main():
    base, candidate = sys.argv[1:3]
    accepted = rows = failed = different = 0
    for folder in sys.argv[3:]:
        for path in sorted(glob.glob(os.path.join(folder, "*.lmx"))):
            a, b = summary(base, path), summary(candidate, path)
            if not a[1].startswith("BOUNDS rows"):
                print("%-32s | not accepted (the probes of a refusal carry no ledger)" % os.path.basename(path))
                continue
            accepted += 1
            found = SUMMARY.match(b[1])
            rows += int(found.group(1))
            failed += int(found.group(6))
            mark = "same" if a == b else "DIFFERENT"
            different += mark == "DIFFERENT"
            print("%-32s | %s | %s" % (os.path.basename(path), mark, b[1]))
    print("BOUNDS-PROBES accepted %d | rows %d | failed %d | summaries different from the base %d" % (accepted, rows, failed, different))


if __name__ == "__main__":
    main()
