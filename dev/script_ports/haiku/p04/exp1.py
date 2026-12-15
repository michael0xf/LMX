"""Measurements of the Python reference of check_lmx_sources.py (run inside the application sandbox).

Usage: python -I -B exp1.py <ref dir> <work dir> <out dir>
Every experiment runs the reference script with cwd = ref dir (unless noted) and records rc, stdout, stderr,
and the report file when one is written. Inputs are created only under <work dir>.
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
SCRIPT = "docs/core_catalog/tools/check_lmx_sources.py"
SCRIPT_ABS = (REF / SCRIPT).as_posix()
OUT.mkdir(parents=True, exist_ok=True)
results = {}


def run(key, args, cwd=REF, report=None):
    cmd = [sys.executable, "-X", "utf8", "-B", SCRIPT_ABS] + list(args)
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=900)
    rec = {"rc": r.returncode, "stdout": r.stdout.decode("utf-8", "replace"),
           "stderr": r.stderr.decode("utf-8", "replace")}
    if report is not None and Path(report).is_file():
        rec["report_bytes"] = Path(report).read_bytes().decode("utf-8", "replace")
    results[key] = rec
    print(f"{key:34} rc {r.returncode} out {len(r.stdout)} err {len(r.stderr)} "
          f"| {rec['stderr'].strip().splitlines()[-1][:110] if rec['stderr'].strip() else ''}")


def clear(func, path, _exc):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


# ---- inputs
if WORK.exists():
    shutil.rmtree(WORK, onexc=clear)
WORK.mkdir(parents=True)
F = "docs/core_catalog/tools/check_lmx_sources.py"
G = "docs/core_catalog/README.ru.md"
R = (OUT / "r.json").as_posix()

# ---- argparse
run("argparse_none", [])
run("argparse_report_no_paths", ["--report"])
run("argparse_report_only_paths_missing", ["--report", R])
run("argparse_unknown_key", ["--bogus", F])
run("argparse_help_short", ["-h"])
run("argparse_help_long", ["--help"])
run("argparse_help_abbrev_he", ["--he"])
run("argparse_report_abbrev", ["--rep", R, F])
run("argparse_report_abbrev_r", ["--r", R, F], report=R)
run("argparse_report_equals", ["--report=" + R, F], report=R)
run("argparse_report_space", ["--report", R, F], report=R)
run("argparse_report_after_path", [F, "--report", R], report=R)
run("argparse_positional_split", [F, "--report", R, G], report=R)
run("argparse_double_dash", ["--", F])
run("argparse_double_dash_report", ["--report", R, "--", F], report=R)
run("argparse_dash_positional", ["-"])
run("argparse_report_value_dash", [F, "--report", "-x"])
run("argparse_report_value_help", [F, "--report", "--help"])
run("argparse_report_empty_equals", [F, "--report="])
run("argparse_report_empty_space", [F, "", ], report=None)
run("argparse_help_with_bogus_after", ["--bogus", "-h"])
run("argparse_help_then_error", [F, "-h", "--bogus"])
run("argparse_help_explicit_arg", [F, "-hx"])
run("argparse_report_last_wins", [F, "--report", R, "--report", (OUT / "r2.json").as_posix()],
    report=(OUT / "r2.json").as_posix())
run("argparse_ab_prefix_two", ["--re", R, F], report=R)

# ---- small inputs for line, path and UTF-8 measurements
W = WORK / "w"
W.mkdir()
samples = {
    "u_invalid_start": b"a\xffb\n",
    "u_invalid_cont_two": b"abc\xe2\x82A\n",
    "u_truncated_eof": b"abc\xc3",
    "u_surrogate_ed": b"\xed\xa0\x80",
    "u_overlong_c0": b"\xc0\x80",
    "u_overlong_e0": b"\xe0\x80\x80",
    "u_f5": b"\xf5\x80\x80\x80",
    "u_f4_big": b"\xf4\x90\x80\x80",
    "u_c3_then_ascii": b"\xc3A",
    "u_eof_two_bytes": b"ab\xe2\x82",
    "u_eof_four_partial": b"ab\xf0\x9f\x99",
    "u_cont_after_f0": b"\xf0\x9f\x41",
}
for name, data in samples.items():
    p = W / (name + ".lmx")
    p.write_bytes(data)
    run("utf8_" + name, [(W / (name + ".lmx")).relative_to(REF).as_posix()] if False else [p.as_posix()])

big = {
    "u_8192_ff_chunk2_start": b"x" * 8192 + b"\xff\n",
    "u_8191_ff_last_of_chunk1": b"x" * 8191 + b"\xff\n",
    "u_straddle_valid": b"x" * 8190 + "\u20ac".encode("utf-8") + b"\n",
    "u_straddle_then_ff": b"x" * 8190 + "\u20ac".encode("utf-8") + b"x" * 800 + b"\xff\n",
    "u_pending_e2_82_then_A": b"x" * 8191 + b"\xe2\x82" + b"A\n",
    "u_pending_e2_then_eof": b"x" * 8191 + b"\xe2",
    "u_eof_in_second_chunk": b"x" * 8192 + b"ab\xe2\x82",
    "u_ff_at_9000": b"x" * 9000 + b"\xff\n",
    "u_ff_after_two_chunks": b"x" * 16384 + b"\xff\n",
}
for name, data in big.items():
    p = W / (name + ".lmx")
    p.write_bytes(data)
    run("utf8_" + name, [p.as_posix()])

# line separators and characters
line_samples = {
    "l_crlf": b"a:\r\n    b: 1\r\n",
    "l_lone_cr": b"a:\r    b: 1\r\r    c: 2\r",
    "l_ff_indent": b"a:\n\x0c    b: 1\n",
    "l_nbsp_blank": "a:\n    b: 1\n\u00a0\n    c: 2\n".encode("utf-8"),
    "l_u2028_in_code": "a: 1\u2028b: 2\n".encode("utf-8"),
    "l_nul": b"a: \x00\n",
    "l_tab_lead": b"a:\n\tb: 1\n",
    "l_repr_stack": b"a: ( [ {\nb: 1\n",
    "l_quote_eof": b"a: 'x\n",
    "l_backslash_eof": b"a: \"x\\\n    y\"\n",
    "l_raw_block": b"=====\nx: 1\n",
    "l_triple_quote": b'a: """x"""\n',
    "l_c_outside": b"a: c.strlen(x)\n",
    "l_c_in_l2": b"L2:\n    a: c.strlen(x)\n",
    "l_repr_quote_paren": b"a: (\n",
    "l_empty": b"",
    "l_only_blank": b"\n\n   \n",
}
for name, data in line_samples.items():
    p = W / (name + ".lmx")
    p.write_bytes(data)
    run("line_" + name, [p.as_posix()])

# path spelling and ordering: pathlib on Windows compares parts case-insensitively; a.lmx vs a-b dir
O = W / "ord"
for rel, data in {"ord/a/x.lmx": b"a: 1\n", "ord/a-b/y.lmx": b"a: 1\n", "ord/a.lmx": b"a: 1\n",
                  "ord/B.lmx": b"a: 1\n", "ord/Z.lmx": b"a: 1\n", "ord/z2.LMX": b"a: 1\n",
                  "ord/q.lm3": b"a: 1\n", "ord/notes.txt": b"a: 1\n", "ord/.lmx": b"a: 1\n",
                  "ord/.x.lmx": b"a: 1\n", "ord/x.lm2": b"a: 1\n"}.items():
    fp = WORK / rel
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_bytes(data)
run("order_dir", ["../" + "work/ord".replace("../", "")] if False else [(WORK / "ord").as_posix()], cwd=REF)
run("order_dedupe_spelling", [(WORK / "ord" / "a.lmx").as_posix(), (WORK / "ORD" / "A.LMX").as_posix()],
    cwd=REF)
run("order_mixed_separators", [(WORK / "ord").as_posix() + "/", (WORK / "ord" / "./a").as_posix()], cwd=REF)
run("empty_set_dir", [(WORK / "empty").as_posix()] if (WORK / "empty").mkdir() is None else [])

# missing and unreadable inputs
run("missing_file", ["build/haiku-negative/missing.lm3"])
run("missing_file_abs", [(WORK / "no" / "such.lmx").as_posix()])
run("missing_file_dotdot", ["docs/core_catalog/../nope.lmx"])
run("dir_as_file_name_with_suffix", [(WORK / "ord" / "a").as_posix()])

denied = WORK / "denied.lmx"
denied.write_bytes(b"a: 1\n")
icacls = subprocess.run(["icacls", str(denied), "/deny", "*S-1-1-0:(R)"], capture_output=True, text=True)
results["icacls_deny"] = {"rc": icacls.returncode, "out": icacls.stdout + icacls.stderr}
print("icacls deny rc", icacls.returncode)
if icacls.returncode == 0:
    run("denied_read", [denied.as_posix()])
    subprocess.run(["icacls", str(denied), "/remove:d", "*S-1-1-0"], capture_output=True)

apos_dir = WORK / "ap'x"
apos_dir.mkdir(exist_ok=True)
run("missing_apostrophe_dir", [(apos_dir / "nope.lmx").as_posix()])
run("missing_backslash_name", [(WORK / "back\\slash" / "nope.lmx").as_posix()] if False else
    [(WORK / "nobackslash_dir" / "nope.lmx").as_posix()])

# report write failures
run("report_nested_dirs", [F, "--report", (OUT / "deep" / "a" / "b" / "r.json").as_posix()],
    report=(OUT / "deep" / "a" / "b" / "r.json").as_posix())
ro = OUT / "readonly_report.json"
ro.write_text("x")
os.chmod(ro, stat.S_IREAD)
run("report_readonly", [F, "--report", ro.as_posix()])
os.chmod(ro, stat.S_IWRITE | stat.S_IREAD)
run("report_is_directory", [F, "--report", (OUT / "adir").as_posix()] if (OUT / "adir").mkdir(exist_ok=True) is None else [])
run("report_empty_string", [F, "--report", ""])

# the full default run on the catalogue
run("full_default", ["docs/core_catalog"], report=(OUT / "full-report.json").as_posix())

(OUT / "exp1.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", OUT / "exp1.json", "keys", len(results))
