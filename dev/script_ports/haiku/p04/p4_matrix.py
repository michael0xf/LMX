"""Comparison of check_lmx_sources.py (Python reference) with the L2 port on copied inputs.

Usage (inside the application sandbox):
    python -I -B p4_matrix.py <ref dir> <port exe> <case dir>
Each case builds a small tree for the Python side and for the port side, runs both with the same arguments and
cwd, and compares rc, stdout bytes, the report bytes (when --report is given) and argparse stderr (prog name
masked). Exception tracebacks of the Python side are not compared (recorded as a difference).
The full catalogue is run once with cwd = the reference tree (no copy); its report and stdout are compared exactly.
"""
import json
import os
import random
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REF = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
M = Path(sys.argv[3]).resolve()
assert REF.is_dir() and EXE.is_file() and M.is_dir()
SCRIPT = (REF / "docs/core_catalog/tools/check_lmx_sources.py").resolve()
assert SCRIPT.is_file()
PROG = re.compile(rb"check_lmx_sources\.(?:py|exe)")


def clear(func, path, _exc):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def build(tree, files, ops=()):
    if tree.exists():
        shutil.rmtree(tree, onexc=clear)
    tree.mkdir(parents=True)
    for rel, data in files.items():
        p = tree / rel
        assert str(p) and p.name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
    for op in ops:
        kind = op[0]
        if kind == "readonly":
            os.chmod(tree / op[1], stat.S_IREAD)
        elif kind == "deny":
            subprocess.run(["icacls", str(tree / op[1]), "/deny", "*S-1-1-0:(RX)"], capture_output=True)
        elif kind == "mkdir":
            (tree / op[1]).mkdir(parents=True, exist_ok=True)


def run(side, tree, args):
    if side == "old":
        cmd = [sys.executable, "-X", "utf8", "-B", str(SCRIPT)] + list(args)
    else:
        cmd = [str(EXE)] + list(args)
    return subprocess.run(cmd, cwd=tree, capture_output=True, timeout=900)


def report_of(tree, args):
    if "--report" not in args:
        return None
    i = list(args).index("--report")
    if i + 1 >= len(args):
        return None
    rp = tree / args[i + 1]
    return rp.read_bytes() if rp.is_file() else b"<absent>"


def unacl(tree, rel):
    subprocess.run(["icacls", str(tree / rel), "/remove:d", "*S-1-1-0"], capture_output=True)


# ---- cases: name -> (files, ops, args, undo)
CASES = {}


def case(name, args, files=None, ops=(), undo=()):
    CASES[name] = (dict(files or {}), list(ops), list(args), list(undo))


A = {"a.lmx": "a: 1\n"}
# argparse forms
case("ap_none", [])
case("ap_report_no_value", ["--report"], A)
case("ap_report_only", ["--report", "r.json"], A)
case("ap_unknown", ["--bogus", "a.lmx"], A)
case("ap_help_short", ["-h"], A)
case("ap_help_long", ["--help"], A)
case("ap_help_abbrev", ["--he"], A)
case("ap_rep_space", ["--rep", "r.json", "a.lmx"], A)
case("ap_r_space", ["--r", "r.json", "a.lmx"], A)
case("ap_equals", ["--report=r.json", "a.lmx"], A)
case("ap_report_space", ["--report", "r.json", "a.lmx"], A)
case("ap_after_path", ["a.lmx", "--report", "r.json"], A)
case("ap_positional_split", ["a.lmx", "--report", "r.json", "b.lmx"], {"a.lmx": "a: 1\n", "b.lmx": "a: 1\n"})
case("ap_double_dash", ["--", "a.lmx"], A)
case("ap_dd_report", ["--report", "r.json", "--", "a.lmx"], A)
case("ap_dash_positional", ["-"], A)
case("ap_report_value_dash", ["a.lmx", "--report", "-x"], A)
case("ap_report_value_help", ["a.lmx", "--report", "--help"], A)
case("ap_report_equals_empty", ["a.lmx", "--report="], A)
case("ap_report_empty_value", ["a.lmx", "--report", ""], A)
case("ap_help_then_bogus", ["a.lmx", "-h", "--bogus"], A)
case("ap_bogus_then_help", ["--bogus", "-h"], A)
case("ap_help_explicit", ["a.lmx", "-hx"], A)
case("ap_help_equals", ["--help=x"], A)
case("ap_report_last_wins", ["a.lmx", "--report", "r1.json", "--report", "r2.json"], A)
case("ap_prefix_re", ["--re", "r.json", "a.lmx"], A)
case("ap_dash_space_word", ["-x y", "a.lmx"], A)
case("ap_negative_number", ["-5", "a.lmx"], A)
case("ap_report_then_two_paths", ["--report", "r.json", "a.lmx", "a.lmx"], A)
case("ap_dd_then_option_text", ["a.lmx", "--", "--report"], A)
case("r2_help_eq_short", ["-h=1", "a.lmx"], A)
case("r2_help_dash_short", ["-h-x", "a.lmx"], A)
case("r2_help_empty_short", ["-h=", "a.lmx"], A)
case("r2_help_chain_dash", ["-hh-x", "a.lmx"], A)
case("r2_help_chain_eq", ["-hh=x", "a.lmx"], A)
case("r2_help_chain_h", ["-hh", "a.lmx"], A)
case("r2_help_hx_then_bogus", ["-hx", "--bogus"], A)
case("r2_help_long_eq_empty", ["--help=", "a.lmx"], A)
case("r2_help_abbrev_eq", ["--he=1", "a.lmx"], A)
case("r2_dd_eq", ["--=x", "a.lmx"], A)
case("r2_dd_eq_empty", ["--=", "a.lmx"], A)
case("r2_report_space_eq", ["--report=r x.json", "a.lmx"], A)
case("r2_report_abbrev_space_eq", ["--rep=r x.json", "a.lmx"], A)
case("r2_report_negative_word", ["a.lmx", "--report", "-1abc"], A)
case("r2_negative_word_name", ["-1abc", "--report", "r.json"])
case("r2_negative_dot_name", ["-.5x", "--report", "r.json"])
case("r2_value_space_dash", ["a.lmx", "--report", "-x y.json"], A)
case("r2_unknown_space_word", ["--x y", "a.lmx"], A)
case("r2_unknown_long", ["--zzz", "a.lmx"], A)
case("r2_report_then_dd_value", ["--report", "--", "a.lmx"], A)
case("r2_suffix_dots_dir", ["sd", "--report", "r.json"],
     {"sd/..lm2": "(\n", "sd/..a.lm3": "(\n", "sd/a..lmx": "(\n", "sd/..lmx": "(\n", "sd/..b.lm2": "c.x\n",
      "sd/...lm2": "(\n", "sd/.x.lm3": "(\n"})
case("r2_suffix_dots_explicit", ["sd/..lm2", "sd/..b.lm2", "--report", "r.json"],
     {"sd/..lm2": "c.x\n", "sd/..b.lm2": "c.x\n"})
case("r2_order_dotted_capital_i", ["di", "--report", "r.json"], {"di/İ.lmx": "(\n", "di/i.lmx": "(\n"})
case("r2_unc_two_leading", ["\\\\localhost\\lmx_no_share_z\\x.lmx", "--report", "r.json"])
case("r2_unc_double_mid", ["\\\\localhost\\lmx_no_share_z\\\\y.lmx", "--report", "r.json"])
case("r2_unc_share_only", ["\\\\localhost\\share", "--report", "r.json"])
case("r2_colon_name", ["a:b:c", "--report", "r.json"])
case("r2_tab_name", ["z\tz", "--report", "r.json"])

# report output
case("rep_nested_dirs", ["a.lmx", "--report", "out/deep/x/r.json"], A)
case("rep_dot_name", ["a.lmx", "--report", "r.json"], A)
case("rep_is_directory", ["a.lmx", "--report", "rdir"], A, ops=[("mkdir", "rdir")])
case("rep_readonly", ["a.lmx", "--report", "ro.json"], {"a.lmx": "a: 1\n", "ro.json": "x"},
     ops=[("readonly", "ro.json")])
case("rep_parent_is_file", ["a.lmx", "--report", "blk/sub/r.json"], {"a.lmx": "a: 1\n", "blk": "file"})
case("rep_empty_name", ["a.lmx", "--report", ""], A)

# sets of files
case("set_empty_dir", ["empty"], ops=[("mkdir", "empty")])
case("set_empty_dir_report", ["empty", "--report", "r.json"], ops=[("mkdir", "empty")])
case("set_dir_no_sources", ["src", "--report", "r.json"], {"src/readme.md": "x", "src/a.py": "y"})
case("set_suffix_case", ["up", "--report", "r.json"],
     {"up/A.LMX": "a: 1\n", "up/b.Lm2": "a: 1\n", "up/c.lm3": "a: 1\n", "up/.lmx": "a: 1\n", "up/d.lmx.txt": "a: 1\n"})
ORD = {"ord/a/x.lmx": "a: 1\n", "ord/a-b/y.lmx": "a: 1\n", "ord/a.lmx": "a: 1\n", "ord/B.lmx": "a: 1\n",
       "ord/Z.lmx": "a: 1\n", "ord/q.lm3": "a: 1\n", "ord/x.lm2": "a: 1\n", "ord/.x.lmx": "a: 1\n",
       "ord/a/Deep/k.lmx": "a: 1\n", "ord/a/Dz.lmx": "a: 1\n", "ord/\u00fc.lmx": "a: 1\n",
       "ord/\u00dc2.lmx": "a: 1\n", "ord/z2.LMX": "a: 1\n", "ord/notes.txt": "a: 1\n"}
case("order_dir_report", ["ord", "--report", "r.json"], ORD)
case("order_dedupe_spelling", ["ord/a.lmx", "ORD/A.LMX", "ord/B.lmx", "ord", "--report", "r.json"], ORD)
case("order_dot_dotdot", ["ord/./a.lmx", "ord/a/../a.lmx", "--report", "r.json"], ORD)
case("order_trailing_sep", ["ord/", "--report", "r.json"], ORD)
case("order_relative_twice", ["ord", "ord", "--report", "r.json"], ORD)

# names and errors that come from the operating system
case("err_missing", ["nope.lmx", "--report", "r.json"])
case("err_missing_nested", ["d/x/nope.lmx", "--report", "r.json"])
case("err_missing_dotdot", ["ord/../nope.lmx", "--report", "r.json"], ORD)
case("err_invalid_name", ["x?.lmx", "--report", "r.json"])
case("err_apostrophe_name", ["a'b.lmx", "--report", "r.json"])
case("err_both_quotes_path", ["a'b\u0022c.lmx"])
case("err_backslash_name", ["back\\slash.lmx", "--report", "r.json"])
case("err_nbsp", ["a\u00a0b.lmx", "--report", "r.json"])
case("err_cyrillic", ["\u0442\u0435\u0441\u0442/\u043d\u0435\u0442.lmx", "--report", "r.json"])
case("err_del", ["x\x7fy.lmx", "--report", "r.json"])
case("err_u2028", ["p\u2028q.lmx", "--report", "r.json"])
case("err_denied_file", ["ro.lmx", "--report", "r.json"], {"ro.lmx": "a: 1\n"}, ops=[("deny", "ro.lmx")],
     undo=[("ro.lmx",)])
case("err_unreadable_subdir", ["u", "--report", "r.json"], {"u/ok.lmx": "a: 1\n", "u/inner/k.lmx": "a: 1\n"},
     ops=[("deny", "u/inner")], undo=[("u/inner",)])
case("err_unreadable_dir_arg", ["v", "--report", "r.json"], {"v/k.lmx": "a: 1\n"}, ops=[("deny", "v")],
     undo=[("v",)])

# UTF-8 decoding (positions, reasons, 8192-byte blocks)
UTF = {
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
    "u_8192_ff": b"x" * 8192 + b"\xff\n",
    "u_8191_ff": b"x" * 8191 + b"\xff\n",
    "u_straddle_valid": b"x" * 8190 + "\u20ac".encode("utf-8") + b"\n",
    "u_straddle_then_ff": b"x" * 8190 + "\u20ac".encode("utf-8") + b"x" * 800 + b"\xff\n",
    "u_pending_e2_82_then_A": b"x" * 8191 + b"\xe2\x82" + b"A\n",
    "u_pending_e2_then_eof": b"x" * 8191 + b"\xe2",
    "u_eof_in_second_chunk": b"x" * 8192 + b"ab\xe2\x82",
    "u_ff_at_9000": b"x" * 9000 + b"\xff\n",
    "u_ff_after_two_chunks": b"x" * 16384 + b"\xff\n",
    "u_pending_f0_then_A": b"x" * 16381 + b"\xf0\x9f\x99" + b"A",
    "u_straddle_2byte_valid": b"x" * 8191 + "\u00e9".encode("utf-8") + b"a: 1\n",
    "u_bom_start": b"\xef\xbb\xbfa: 1\n",
    "u_valid_cyrillic": "a: \u0436\n".encode("utf-8"),
}
for name, data in UTF.items():
    case(name, [name + ".lmx", "--report", "r.json"], {name + ".lmx": data})

# line and literal rules
LINES = {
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
    "l_cutter_dedent": b"a:\n    b:\n        c: 1\n---\nd: 2\n",
    "l_multi_level_bad": b"a:\n    b:\n        c:\n            d: 1\n  e: 2\n",
    "l_backtick_double": b"a: `x``y`\n",
    "l_closer_mismatch": b"a: ( ] )\n",
    "l_end_cutter": b"L2:\n    a: 1\nend: x\n",
    "l_blank_closes_paren": b"a: (\n\nb: 1\n",
    "l_comment_only": b"# only a comment\n   # indented comment\n",
    "l_hash_in_literal": b'a: "x # y"\n',
    "l_return_after_blank": b"a:\n\n    return: 1\n",
    "l_formfeed_blank": b"a:\n\x0c\nb: 1\n",
    "l_ws_mixed_lead": b"a:\n \x0c b: 1\n",
    "l_literal_across_lines": b'a: "x\\\ny"\nb: 1\n',
    "l_c_after_literal": b'L2:\n    a: "c.x" c.strlen(y)\n',
    "l_c_word_before": b"L2:\n    a: xc.strlen(y)\n",
    "l_eq_long_line": b"=" * 81 + b"\n",
    "l_eq_exact_80": b"=" * 80 + b"\n",
    "l_eq_with_tail": b"===  \t\n===x\n",
}
for name, data in LINES.items():
    case(name, [name + ".lmx", "--report", "r.json"], {name + ".lmx": data})
    case(name + "_lm2", [name + ".lm2", "--report", "r.json"], {name + ".lm2": data})

# files with the same name in several spellings: explicit files are checked as given
case("explicit_missing_and_present", ["a.lmx", "nope.lmx", "--report", "r.json"], A)


# ---- deterministic random sources (the line rules at scale)
TOKENS = ["a", "b", "c.", "c.x", "L2:", "L2 :", "---", "end:", "end", "=====", "(", ")", "[", "]", "{", "}",
          "'", '"', "`", "\\", "#", " ", "  ", "\t", "\u00a0", "\x0c", "\u2028", "1", ":", "x:", "--", "\u00e9",
          "\u20ac", "\x00", "\u3000", "return:", "throw", "break", "else:", "~"]
TERMS = ["\n", "\n", "\n", "\r\n", "\r"]
rng = random.Random(20261129)
for k in range(60):
    lines = []
    for _ in range(rng.randint(3, 30)):
        if rng.random() < 0.15:
            lines.append(rng.choice(["", "   ", "\t", " \u00a0"]))
            continue
        depth = rng.randint(0, 5)
        pad = " " * (4 * depth) if rng.random() < 0.8 else " " * rng.randint(0, 9)
        toks = [rng.choice(TOKENS) for _ in range(rng.randint(1, 6))]
        lines.append(pad + " ".join(toks))
    text = ""
    for ln in lines:
        text += ln + rng.choice(TERMS)
    name = "rand_%02d" % k
    case(name, [name + ".lmx", "--report", "r.json"], {name + ".lmx": text.encode("utf-8", "surrogatepass")})
    # the same content as a .lm2 file (c.* allowed outside L2) and as a directory member
    case(name + "_dir", ["dir_" + name, "--report", "r.json"], {"dir_" + name + "/" + name + ".lmx": text.encode("utf-8")})

# ---- run
results = []
bad = []
for name in CASES:
    files, ops, args, undo = CASES[name]
    res = {}
    for side in ("old", "new"):
        tree = M / name / side
        build(tree, files, ops)
        r = run(side, tree, args)
        rep = report_of(tree, args)
        res[side] = {"rc": r.returncode, "stdout": PROG.sub(b"PROG", r.stdout),
                     "stderr": PROG.sub(b"PROG", r.stderr), "report": rep}
        for rel in [u[0] for u in undo]:
            unacl(tree, rel)
        (M / name / (side + ".stdout")).write_bytes(r.stdout)
        (M / name / (side + ".stderr")).write_bytes(r.stderr)
    o, n = res["old"], res["new"]
    diffs = []
    if o["rc"] != n["rc"]:
        diffs.append("rc")
    if o["stdout"] != n["stdout"]:
        diffs.append("stdout")
    if o["report"] != n["report"]:
        diffs.append("report")
    if o["rc"] == 2 and o["stderr"] != n["stderr"]:
        diffs.append("argparse-stderr")
    if o["rc"] == 1 and b"Traceback" in o["stderr"] and b"Traceback" not in n["stderr"]:
        diffs.append("traceback-text-only")
    verdict = "SAME" if not [d for d in diffs if d != "traceback-text-only"] else "DIFF " + " ".join(diffs)
    if diffs and verdict.startswith("DIFF"):
        bad.append(name)
    print(f"{name:30} rc {o['rc']}|{n['rc']} out {len(o['stdout']):>5}|{len(n['stdout']):<5} "
          f"report {'same' if o['report'] == n['report'] else 'DIFF'} {verdict}")
    results.append({"case": name, "rc_old": o["rc"], "rc_new": n["rc"], "stdout_same": o["stdout"] == n["stdout"],
                    "report_same": o["report"] == n["report"], "diffs": diffs, "verdict": verdict})

# ---- the full catalogue, run in place (cwd = the reference tree), reports compared exactly
out_dir = M / "full"
out_dir.mkdir(parents=True, exist_ok=True)
full = {}
for side in ("old", "new"):
    rp = out_dir / (side + "-report.json")
    if rp.exists():
        rp.unlink()
    args = ["docs/core_catalog", "--report", rp.as_posix()]
    r = run(side, REF, args)
    full[side] = {"rc": r.returncode, "stdout": r.stdout, "report": rp.read_bytes() if rp.is_file() else None,
                  "stderr": PROG.sub(b"PROG", r.stderr)}
o, n = full["old"], full["new"]
fsame = o["rc"] == n["rc"] and o["stdout"] == n["stdout"] and o["report"] == n["report"]
print(f"{'full_catalogue':30} rc {o['rc']}|{n['rc']} out {len(o['stdout'])}|{len(n['stdout'])} "
      f"report {len(o['report'] or b'')}|{len(n['report'] or b'')} {'SAME' if fsame else 'DIFF'}")
results.append({"case": "full_catalogue", "rc_old": o["rc"], "rc_new": n["rc"], "verdict": "SAME" if fsame else "DIFF"})
if not fsame:
    bad.append("full_catalogue")

(M / "p4-matrix-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("cases", len(results), "different", len(bad), bad)
