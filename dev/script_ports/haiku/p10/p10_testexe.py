"""Runs the LMX test program on the good cases and on broken copies (inside the application sandbox).

Usage: python -I -B p10_testexe.py <test exe> <cases dir> <work dir>
Checks: good run (exit 0, the pass line); one broken expectation per kind (exit 1, FAIL with that case name, and no
later case reported); a missing expected file (exit 2); no argument (exit 2); missing directory (exit 2).
"""
import shutil
import stat
import subprocess
import sys
from pathlib import Path

EXE = Path(sys.argv[1]).resolve()
CASES = Path(sys.argv[2]).resolve()
WORK = Path(sys.argv[3]).resolve()


def clear(func, path, _exc):
    import os
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def run(args):
    r = subprocess.run([str(EXE)] + args, capture_output=True, timeout=600)
    return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")


def fresh_copy(label):
    dst = WORK / label
    if dst.exists():
        shutil.rmtree(dst, onexc=clear)
    shutil.copytree(CASES, dst)
    return dst


results = []


def check(label, ok, detail):
    results.append(ok)
    print(("OK   " if ok else "BAD  ") + label + " :: " + detail, flush=True)


names = sorted(p.name[:-3] for p in CASES.glob("*.in"))
assert len(names) == 44, len(names)

rc, out, err = run([str(CASES)])
check("good run", rc == 0 and "normalize_lmx_closers: 44 cases passed" in out and err == "",
      "rc %d stdout %r stderr %r" % (rc, out.strip()[:80], err.strip()[:120]))

rc, out, err = run([str(CASES), str(CASES)])
check("two arguments", rc == 2, "rc %d stderr %r" % (rc, err.strip()[:100]))

rc, out, err = run([])
check("no argument", rc == 2 and "usage:" in err, "rc %d stderr %r" % (rc, err.strip()[:100]))

rc, out, err = run([str(WORK / "no_such_dir")])
check("missing directory", rc == 2 and "cannot be read" in err, "rc %d stderr %r" % (rc, err.strip()[:120]))

# broken expectations: each one must fail at its own case, and no later case may be reported
mutations = [
    ("out of case 3", "%s.out" % names[2], lambda b: b + b"\n"),
    ("records of checked_named_close", "%s.records" % next(n for n in names if "checked_named_close" in n),
     lambda b: b.replace(b'"line": ', b'"line": 1')),
    ("warnings of mix case", "%s.warnings" % next(n for n in names if "mix_left" in n),
     lambda b: b.replace(b"Mix requires", b"Mix needs")),
    ("input of case 12 missing", "%s.in" % names[11], None),
]
for label, relpath, change in mutations:
    d = fresh_copy(label.replace(" ", "_"))
    target = d / relpath
    if change is None:
        target.unlink()
    else:
        before = target.read_bytes()
        after = change(before)
        assert after != before, label
        target.write_bytes(after)
    rc, out, err = run([str(d)])
    case = relpath.rsplit(".", 1)[0]
    first_fail = err.strip().split("\n")[0] if err.strip() else ""
    later = [n for n in names[names.index(case) + 1:] if n in err]
    if change is None:
        ok = rc == 2 and ("cannot be read" in err)
    else:
        ok = rc == 1 and first_fail.startswith("FAIL %s:" % case) and not later and out == ""
    check(label, ok, "rc %d first %r later %r" % (rc, first_fail[:110], later))

failed = results.count(False)
print("CHECKS", len(results), "failed", failed, flush=True)
