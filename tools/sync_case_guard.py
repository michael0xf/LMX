# The case guard of the mirror sync (for mac-opus to place in tools/ next to sync_lmx_mirrors.sh).
# On a case-insensitive disk a copy cannot take a case-only rename: it writes into the old name, and git keeps the old path.
#   start  MIRROR        refuse if the index already has staged paths; the sync stages only its own
#   rename MIRROR LIST   before the copy: each path of LIST (NUL-separated, the copy's list) that differs from a tracked path only by
#                        letter case is renamed in the mirror in two steps through a temporary name
#   check  MIRROR SCOPE  before the commit: each staged path is inside SCOPE ('.' = all) or is a case-only rename; else refuse and name them
# Exit 0: fine. Exit 1: refused, the paths on stderr. The commit must be a plain `git commit`: `git commit --only` refuses a
# staged case-only rename ("will not add file alias") and `--only -- SCOPE` leaves it out.
import subprocess
import sys


def git(mirror, *args):
    run = subprocess.run(["git", "-c", "core.quotePath=false", "-C", mirror, *args],
                         capture_output=True, text=True)
    if run.returncode != 0:
        raise SystemExit(f"git {' '.join(args)}: {run.stderr.strip()}")
    return run.stdout


def staged(mirror):
    rows = []
    for line in git(mirror, "diff", "--cached", "-M", "--name-status").splitlines():
        cols = line.split("\t")
        rows.append((cols[0], cols[1], cols[2] if len(cols) > 2 else None))
    return rows


def case_only(old, new):
    return old != new and old.lower() == new.lower()


def start(mirror):
    left = [a if b is None else b for _, a, b in staged(mirror)]
    if left:
        print("STOP: the mirror index already has staged paths; the sync does not commit them:", file=sys.stderr)
        for p in left:
            print("  " + p, file=sys.stderr)
        return 1
    return 0


def rename(mirror, listfile):
    by_lower = {}
    for t in git(mirror, "ls-files").splitlines():
        by_lower.setdefault(t.lower(), []).append(t)
    with open(listfile, "rb") as fh:
        items = [x for x in fh.read().split(b"\0") if x]
    for raw in items:
        p = raw.decode("utf-8")
        if p.startswith("./"):
            p = p[2:]
        for q in by_lower.get(p.lower(), []):
            if q != p:
                tmp = q + ".case-tmp"
                git(mirror, "mv", "--", q, tmp)
                git(mirror, "mv", "--", tmp, p)
                print(f"renamed by case: {q} -> {p}")
    return 0


def check(mirror, scope):
    bad = []
    for st, a, b in staged(mirror):
        if st.startswith("R") and b is not None and case_only(a, b):
            continue
        path = a if b is None else b
        if scope in ("", ".") or path.startswith(scope):
            continue
        bad.append(path)
    if bad:
        print(f"STOP: staged paths outside the scope {scope}; the commit is refused:", file=sys.stderr)
        for p in bad:
            print("  " + p, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("start", "rename", "check"):
        raise SystemExit(__doc__)
    mode, mirror = sys.argv[1], sys.argv[2]
    if mode == "start":
        sys.exit(start(mirror))
    if mode == "rename":
        sys.exit(rename(mirror, sys.argv[3]))
    sys.exit(check(mirror, sys.argv[3]))
