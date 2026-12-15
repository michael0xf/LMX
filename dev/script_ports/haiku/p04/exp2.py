"""Second measurement pass for check_lmx_sources.py (inside the application sandbox).

Usage: python -I -B exp2.py <ref dir> <work dir> <out dir>
Covers: file order and dedupe through the report, unreadable directories, invalid Windows names,
report directory creation failures, repr of non-printable characters, argparse forms with "--".
"""
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REF = Path(sys.argv[1]).resolve()
WORK = Path(sys.argv[2]).resolve()
OUT = Path(sys.argv[3]).resolve()
SCRIPT_ABS = (REF / "docs/core_catalog/tools/check_lmx_sources.py").as_posix()
OUT.mkdir(parents=True, exist_ok=True)
results = {}


def run(key, args, cwd=REF, report=None):
    args = list(args)
    if report is not None and "--report" not in args:
        args += ["--report", report]
    cmd = [sys.executable, "-X", "utf8", "-B", SCRIPT_ABS] + args
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=900)
    rec = {"rc": r.returncode, "stdout": r.stdout.decode("utf-8", "replace"),
           "stderr": r.stderr.decode("utf-8", "replace")}
    if report is not None and Path(report).is_file():
        rec["report_bytes"] = Path(report).read_bytes().decode("utf-8", "replace")
    results[key] = rec
    last = rec["stderr"].strip().splitlines()
    print(f"{key:34} rc {r.returncode} out {len(r.stdout)} err {len(r.stderr)} | {last[-1][:100] if last else ''}")


def clear(func, path, _exc):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def acl(path, rights):
    return subprocess.run(["icacls", str(path), "/deny", f"*S-1-1-0:({rights})"], capture_output=True, text=True).returncode


def unacl(path):
    subprocess.run(["icacls", str(path), "/remove:d", "*S-1-1-0"], capture_output=True)


if WORK.exists():
    shutil.rmtree(WORK, onexc=clear)
WORK.mkdir(parents=True)

# ---- order and dedupe, seen through the report of the directory argument
O = WORK / "ord"
for rel in ["ord/a/x.lmx", "ord/a-b/y.lmx", "ord/a.lmx", "ord/B.lmx", "ord/Z.lmx", "ord/q.lm3",
            "ord/notes.txt", "ord/.lmx", "ord/.x.lmx", "ord/x.lm2", "ord/a/Deep/k.lmx", "ord/a/Dz.lmx",
            "ord/ü.lmx", "ord/Ü2.lmx", "ord/z2.LMX"]:
    fp = WORK / rel
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_bytes(b"a: 1\n")
run("order_dir_report", [O.as_posix()], report=(OUT / "order.json").as_posix())
run("order_two_args_dedupe", [(O / "a.lmx").as_posix(), (WORK / "ORD" / "A.LMX").as_posix(),
                              (O / "B.lmx").as_posix(), O.as_posix()],
    report=(OUT / "order2.json").as_posix())
run("order_relative_and_dot", ["../work/ord/a.lmx".replace("../", "") if False else "x"] if False else
    [(O / "." / "a.lmx").as_posix(), (O / "a" / ".." / "a.lmx").as_posix()],
    report=(OUT / "order3.json").as_posix())

# ---- invalid Windows name and missing parent of a report
run("invalid_name_question", [(WORK / "x?.lmx").as_posix()])
blocker = WORK / "blocker"
blocker.write_text("file, not a directory")
run("report_parent_is_file", [(WORK / "ord" / "a.lmx").as_posix(),
                              "--report", (blocker / "sub" / "r.json").as_posix()])

# ---- repr of non-printable and printable characters in messages
run("repr_nbsp_name", [(WORK / "a b.lmx").as_posix()])
run("repr_cyrillic_name", [(WORK / "тест" / "нет.lmx").as_posix()])
run("repr_del_name", [(WORK / "x\x7fy.lmx").as_posix()])
run("repr_u2028_name", [(WORK / "p q.lmx").as_posix()])
run("repr_both_quotes", [(WORK / "a'b\"c.lmx").as_posix()])

# ---- unreadable directories (pathlib rglob behaviour)
U = WORK / "unread"
(U / "inner").mkdir(parents=True)
(U / "inner" / "k.lmx").write_bytes(b"a: 1\n")
(U / "ok.lmx").write_bytes(b"a: 1\n")
rc = acl(U / "inner", "RX")
results["icacls_inner"] = {"rc": rc}
run("unreadable_subdir_under_dir", [U.as_posix()], report=(OUT / "unread-sub.json").as_posix())
unacl(U / "inner")
V = WORK / "unread_top"
V.mkdir()
(V / "k.lmx").write_bytes(b"a: 1\n")
rc2 = acl(V, "RX")
results["icacls_top"] = {"rc": rc2}
run("unreadable_dir_arg", [V.as_posix()], report=(OUT / "unread-top.json").as_posix())
unacl(V)

# ---- argparse with "--" and bare positional forms
F = "docs/core_catalog/tools/check_lmx_sources.py"
run("argparse_positional_after_dd_run", [F, "--", (WORK / "ord" / "a.lmx").as_posix()])
run("argparse_space_dash_word", ["-x y", F])
run("argparse_neg_number_path", ["-5", F])
run("argparse_report_empty_name_dir", [F, "--report", "rr.json"], report=None)
run("argparse_report_equals_then_bare", [F, "--report=" + (OUT / "eq.json").as_posix(), "--report"])

(OUT / "exp2.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", OUT / "exp2.json", "keys", len(results))
