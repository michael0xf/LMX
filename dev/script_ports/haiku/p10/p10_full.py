"""Full-corpus run of the normalizer on one side at a time, each side on its own copy of docs.

Usage (inside the application sandbox):
    python -I -B p10_full.py <docs source dir> <reference script> <exe> <work dir> <sides> [steps]
  sides: ref or port (comma list, one side per command keeps each sandbox command under its time limit)
  steps: any of check,write,write2 in that order (default: all three; write2 needs write in the same command)
Results of each side are merged into <work>/p10-full-results.json. The comparison is printed when both sides have
all three steps: stdout, exit status, report bytes and the changed-file counts per step, and the final tree.
"""
import hashlib
import json
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

DOCS = Path(sys.argv[1]).resolve()
REF = Path(sys.argv[2]).resolve()
EXE = Path(sys.argv[3]).resolve()
WORK = Path(sys.argv[4]).resolve()
SIDES = sys.argv[5].split(",") if len(sys.argv) > 5 else ["ref", "port"]
STEPS_ASKED = sys.argv[6].split(",") if len(sys.argv) > 6 else ["check", "write", "write2"]
assert DOCS.is_dir() and REF.is_file() and EXE.is_file()
ALL_STEPS = ("check", "write", "write2")
assert all(s in ALL_STEPS for s in STEPS_ASKED), STEPS_ASKED
WORK.mkdir(parents=True, exist_ok=True)


def clear(func, path, _exc):
    import os
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def tree_hash(root):
    out = {}
    for p in sorted((root / "docs").rglob("*")):
        if p.is_file():
            out[p.relative_to(root).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def run(side, args):
    cwd = WORK / side
    if side == "ref":
        cmd = [sys.executable, "-X", "utf8", "-B", str(cwd / "docs" / "tools" / "normalize_lmx_closers.py")] + args
    else:
        cmd = [str(EXE)] + args
    t0 = time.perf_counter()
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=3000)
    return r, time.perf_counter() - t0


STEP_ARGS = {
    "check": (["docs", "--markdown", "--check", "--report", "check.json"], "check.json"),
    "write": (["docs", "--markdown", "--write", "--relative-to", "docs", "--report", "write.json"], "write.json"),
    "write2": (["docs", "--markdown", "--write", "--relative-to", "docs", "--report", "write2.json"], "write2.json"),
}

results_file = WORK / "p10-full-results.json"
results = json.loads(results_file.read_text(encoding="utf-8")) if results_file.is_file() else {}

for side in SIDES:
    root = WORK / side
    if root.exists():
        shutil.rmtree(root, onexc=clear)
    root.mkdir(parents=True)
    shutil.copytree(DOCS, root / "docs")
    rec = results.get(side, {})
    prev = tree_hash(root)
    ran = []
    for name in ALL_STEPS:
        if name not in STEPS_ASKED:
            continue
        args, rep = STEP_ARGS[name]
        r, secs = run(side, args)
        rp = root / rep
        now = tree_hash(root)
        changed = sorted(k for k in set(prev) | set(now) if prev.get(k) != now.get(k))
        rec[name] = {"rc": r.returncode, "seconds": round(secs, 1), "stdout": r.stdout.decode("utf-8", "replace"),
                     "stderr_tail": r.stderr.decode("utf-8", "replace")[-400:],
                     "report_sha256": hashlib.sha256(rp.read_bytes()).hexdigest() if rp.is_file() else None,
                     "report_bytes": rp.stat().st_size if rp.is_file() else None,
                     "changed_files": len(changed), "changed_sample": changed[:8]}
        prev = now
        ran.append(name)
        print(f"{side:5} {name:6} rc {r.returncode} {secs:8.1f}s stdout {r.stdout[:200]!r} "
              f"report {rec[name]['report_bytes']} changed {len(changed)}", flush=True)
    rec["steps_ran_last"] = ran
    if "write2" in ran:
        rec["final_tree_sha256"] = hashlib.sha256(json.dumps(tree_hash(root), sort_keys=True).encode()).hexdigest()
    results[side] = rec
    results_file.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if not all(s in results and all(n in results[s] for n in ALL_STEPS) for s in ("ref", "port")):
    print("recorded", {s: sorted(n for n in ALL_STEPS if n in results.get(s, {})) for s in ("ref", "port")},
          "- comparison waits for the other side")
    sys.exit(0)
same = True
for name in ALL_STEPS:
    a, b = results["ref"][name], results["port"][name]
    for key in ("rc", "stdout", "report_sha256", "changed_files"):
        if a[key] != b[key]:
            same = False
            print("DIFF", name, key, a[key] if key != "stdout" else a[key][:120], b[key] if key != "stdout" else b[key][:120])
ref_tree = results["ref"].get("final_tree_sha256")
port_tree = results["port"].get("final_tree_sha256")
if ref_tree is None or port_tree is None or ref_tree != port_tree:
    same = False
    print("DIFF final tree", ref_tree, port_tree)
print("FULL CORPUS", "SAME" if same else "DIFFERENT")
