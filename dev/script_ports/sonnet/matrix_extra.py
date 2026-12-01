"""Throwaway: run the documented differences between the reference and the port, to record what really happens."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
V = Path("docs/com.mtk.map/validation")
S = "coverage_storage.json"


def edit(fn):
    def go(d):
        p = d / V / S
        doc = json.loads(p.read_text(encoding="utf-8"))
        fn(doc)
        p.write_bytes((json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return go


def set_first(key, value):
    return edit(lambda x: x["entries"][0].update({key: value}))


def extra_row(method):
    def f(x):
        r = dict(x["entries"][0])
        r["method"] = method
        x["entries"].append(r)
    return edit(f)


def float_line(x):
    x["entries"][0]["line"] = float(x["entries"][0]["line"])


cases = [("nul_status", set_first("status", "a\x00b")), ("number_status", set_first("status", 5)),
         ("null_status", set_first("status", None)), ("float_line", edit(float_line)),
         ("negative_line", set_first("line", -1)), ("unicode_repr", extra_row("n\u0085x y"))]
for name, mut in cases:
    out = []
    for side in ("old", "new"):
        d = M / name / side
        shutil.copytree(M / "template", d)
        mut(d)
        before = (d / V / "coverage_summary.json").read_bytes()
        if side == "new":
            shutil.copy2(EXE, d / V / "check_coverage.exe")
            r = subprocess.run([(V / "check_coverage.exe").as_posix()], executable=str(d / V / "check_coverage.exe"),
                               cwd=d, capture_output=True, timeout=60)
        else:
            r = subprocess.run([sys.executable, "-X", "utf8", "-B", (V / "check_coverage.py").as_posix()],
                               cwd=d, capture_output=True, timeout=60)
        lines = [p for p in r.stderr.split(b"\n") if p.strip()]
        tail = lines[-1].decode("utf-8", "replace").strip() if lines else ""
        changed = (d / V / "coverage_summary.json").read_bytes() != before
        out.append(f"{side}: rc {r.returncode} summary-rewritten {changed} stderr-last {tail[:150]!r}")
    print(name)
    for line in out:
        print("   " + line)
