"""Throwaway acceptance comparison: Python reference against the built LMX port on identical copied inputs."""
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
V = Path("docs/com.mtk.map/validation")
S, T, I = "coverage_storage.json", "coverage_tags.json", "java_method_inventory.json"


def rd(d, n):
    return json.loads((d / V / n).read_text(encoding="utf-8"))


def wr(d, n, doc):
    (d / V / n).write_bytes((json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def edit(name, fn):
    def go(d):
        doc = rd(d, name)
        fn(doc)
        wr(d, name, doc)
    return go


def m_overlap(d):
    m = rd(d, T)["methods"][0]
    s = rd(d, S)
    row = dict(s["entries"][0])
    row.update(source="com.mtk.map/" + m["original_archive_path"].split("com.mtk.map/", 1)[1],
               method=m["name"], line=m["line"])
    row["class"] = m["class"]
    s["entries"].append(row)
    wr(d, S, s)


def m_extra(x):
    r = dict(x["entries"][0])
    r["method"] = "absent"
    x["entries"].append(r)


def m_shift(x):
    for k, r in enumerate(x["entries"]):
        if k % 2 == 0:
            r["line"] = r["line"] * 11 + 7


def m_crlf(d):
    for n in (S, T, I):
        p = d / V / n
        p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))


def setst(v):
    def f(x):
        x["entries"][0]["status"] = v
    return edit(S, f)


def m_apos(d):
    s = rd(d, S)
    inv = rd(d, I)
    r = s["entries"][0]
    path = r["source"].split("com.mtk.map/", 1)[1]
    for row in inv["declarations"]:
        same = (row["source_path"].split("java_original/", 1)[1], row["class"], row["name"], row["line"])
        if same == (path, r["class"], r["method"], r["line"]):
            row["name"] = "o'k"
    r["method"] = "o'k"
    wr(d, S, s)
    wr(d, I, inv)


def weird(x):
    base = x["entries"][0]
    names = ["o'k", 'q"q', "both'\"", "back\\slash", "t\tn\nr\r", "ctl\x01\x1f\x7f", "ünï€😀",
             "", " ", "a", "a$1", "aa", "A"]
    for name in names:
        r = dict(base)
        r["method"] = name
        x["entries"].append(r)
        r = dict(base)
        r["class"] = name
        r["line"] = 7
        x["entries"].append(r)
    for path in ["a.java", "a.java2", "a", "z/ü.java"]:
        for line in [100, 9, 10, 0, 4000000000]:
            r = dict(base)
            r["source"] = "x/com.mtk.map/" + path
            r["line"] = line
            x["entries"].append(r)


def m_markertwice(x):
    r = dict(x["entries"][0])
    r["source"] = "com.mtk.map/com.mtk.map/q.java"
    x["entries"].append(r)


def m_ties(d):
    s = rd(d, S)
    s["entries"] = s["entries"][300:]
    wr(d, S, s)
    t = rd(d, T)
    t["methods"] = t["methods"][:200]
    wr(d, T, t)


def m_empty(d):
    for n, k in ((S, "entries"), (T, "methods"), (I, "declarations")):
        doc = rd(d, n)
        doc[k] = []
        wr(d, n, doc)


def m_empty_storage(d):
    s = rd(d, S)
    inv = rd(d, I)
    keys = {(r["source"].split("com.mtk.map/", 1)[1], r["class"], r["method"], r["line"]) for r in s["entries"]}
    inv["declarations"] = [r for r in inv["declarations"]
                           if (r["source_path"].split("java_original/", 1)[1], r["class"], r["name"], r["line"])
                           not in keys]
    s["entries"] = []
    wr(d, S, s)
    wr(d, I, inv)


def insert_before_first_status(d, text):
    p = d / V / S
    t = p.read_text(encoding="utf-8")
    i = t.index('"status"', t.index('"entries"'))
    p.write_bytes((t[:i] + text + t[i:]).encode("utf-8"))


def m_lone(d):
    p = d / V / S
    t = p.read_text(encoding="utf-8")
    mark = '"status": "'
    i = t.index(mark, t.index('"entries"')) + len(mark)
    p.write_bytes((t[:i] + "\\ud800" + t[i:]).encode("utf-8"))


def m_nostatus_dup(x):
    x["entries"][0].pop("status")
    x["entries"].insert(1, x["entries"][1])


def m_append(d, name, tail):
    p = d / V / name
    p.write_bytes(p.read_bytes() + tail)


def m_bom(d):
    p = d / V / S
    p.write_bytes(b"\xef\xbb\xbf" + p.read_bytes())


cases = [
    ("pass", None),
    ("dupmap", edit(S, lambda x: x["entries"].insert(0, x["entries"][0]))),
    ("duptags", edit(T, lambda x: x["methods"].append(x["methods"][3]))),
    ("dupinv", edit(I, lambda x: x["declarations"].insert(0, x["declarations"][0]))),
    ("overlap", m_overlap),
    ("missing", edit(S, lambda x: x["entries"].pop(0))),
    ("missing_tags", edit(T, lambda x: x["methods"].pop())),
    ("extra", edit(S, m_extra)),
    ("allgone", edit(S, lambda x: x.update(entries=[]))),
    ("shift", edit(S, m_shift)),
    ("ties", m_ties),
    ("weird", edit(S, weird)),
    ("markertwice", edit(S, m_markertwice)),
    ("reverse", edit(S, lambda x: x["entries"].reverse())),
    ("reverse_tags", edit(T, lambda x: x["methods"].reverse())),
    ("crlf", m_crlf),
    ("nonascii", setst("ГОТОВО")),
    ("quote", setst('A "quoted" status')),
    ("backslash", setst("A\\B")),
    ("controls", setst("\"\\\b\f\n\r\t\x01\x1f\x7f/€😀  ")),
    ("emptystatus", setst("")),
    ("apostrophe", m_apos),
    ("nostatus_dup", edit(S, m_nostatus_dup)),
    ("dupkey", lambda d: insert_before_first_status(d, '"status": "FIRST", ')),
    ("empty_storage", m_empty_storage),
    ("empty_all", m_empty),
    ("badjson", lambda d: m_append(d, T, b"x")),
    ("bom", m_bom),
    ("lone", m_lone),
    ("nomarker", edit(S, lambda x: x["entries"][0].update(source="nowhere"))),
    ("noinput", lambda d: (d / V / T).unlink()),
    ("readonly", lambda d: os.chmod(d / V / "coverage_summary.json", stat.S_IREAD)),
]


def last(b):
    parts = [p for p in b.split(b"\n") if p.strip()]
    return parts[-1] if parts else b""


bad = []
for name, mut in cases:
    res = {}
    for side in ("old", "new"):
        d = M / name / side
        shutil.copytree(M / "template", d)
        if mut:
            mut(d)
        if side == "new":
            shutil.copy2(EXE, d / V / "check_coverage.exe")
            r = subprocess.run([(V / "check_coverage.exe").as_posix()], executable=str(d / V / "check_coverage.exe"),
                               cwd=d, capture_output=True, timeout=60)
        else:
            r = subprocess.run([sys.executable, "-X", "utf8", "-B", (V / "check_coverage.py").as_posix()],
                               cwd=d, capture_output=True, timeout=60)
        res[side] = (r.returncode, r.stdout, r.stderr, (d / V / "coverage_summary.json").read_bytes())
        (M / name / (side + ".stdout")).write_bytes(r.stdout)
        (M / name / (side + ".stderr")).write_bytes(r.stderr)
    o, n = res["old"], res["new"]
    diffs = [w for w, same in (("rc", o[0] == n[0]), ("stdout", o[1] == n[1]), ("summary", o[3] == n[3])) if not same]
    lo, ln = last(o[2]), last(n[2])
    asserted = lo.startswith(b"AssertionError")
    if asserted and lo != ln:
        diffs.append("assert-line")
    note = ""
    if lo and not asserted:
        note = "  old=%s | new=%s" % (lo.split(b":")[0].decode("utf-8", "replace")[:40],
                                      ln.decode("utf-8", "replace").strip()[:110])
    verdict = "SAME" if not diffs else "DIFF " + " ".join(diffs)
    print(f"{name:14} rc {o[0]}|{n[0]} out {len(o[1]):>3}|{len(n[1]):<3} last {len(lo):>5}|{len(ln):<5} {verdict}{note}")
    if diffs:
        bad.append(name)
print("cases", len(cases), "different", bad)

# Invocation forms from other directories, including a directory with a space and Cyrillic letters.
odd = M / "каталог с пробелом"
shutil.copytree(M / "template", odd)
shutil.copy2(EXE, odd / V / "check_coverage.exe")
exe = odd / V / "check_coverage.exe"
ref = (M / "pass" / "old" / V / "coverage_summary.json").read_bytes()
forms = (("relative-from-root", (V / "check_coverage.exe").as_posix(), odd),
         ("full-path-other-cwd", str(exe), M),
         ("bare-name-other-cwd", "check_coverage.exe", M),
         ("no-extension", "check_coverage", odd / V))
for label, argv0, cwd in forms:
    shutil.copy2(M / "template" / V / "coverage_summary.json", odd / V / "coverage_summary.json")
    r = subprocess.run([argv0, "ignored", "--args"], executable=str(exe), cwd=cwd, capture_output=True, timeout=60)
    print(label, "rc", r.returncode, "stdout", len(r.stdout), "summary-equals-reference",
          (odd / V / "coverage_summary.json").read_bytes() == ref, r.stderr.strip()[:80])
print("stray files in the other cwd:", sorted(p.name for p in M.glob("coverage_*")))
