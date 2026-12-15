"""Throwaway acceptance comparison for queue item 4: check_lmx_sources.py against the port on copied inputs."""
import msvcrt
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
REF = Path(sys.argv[3]).resolve()
FULL = Path(sys.argv[4]).resolve()
TOOLS = Path("docs/core_catalog/tools")
B = chr(92)


def files(spec, extra=None):
    def go(d):
        for rel, data in spec.items():
            p = d / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        if extra:
            extra(d)
    return go


def one(data, name="t/a.lmx"):
    return files({name: data}), ["t", "--report", "r.json"]


BASE = {"t/a.lmx": "a:\n    c.x\n", "t/b.lm2": "c.y (1)\n", "t/c.txt": "( c.z\n"}
CASES = []


def case(name, setup, args, hold=None):
    CASES.append((name, setup, args, hold))


def text(name, data, fname="t/a.lmx"):
    s, a = one(data, fname)
    case(name, s, a)


case("plain", files(BASE), ["t"])
case("plain_report", files(BASE), ["t", "--report", "r.json"])
case("explicit_txt", files(BASE), ["t/c.txt", "--report", "r.json"])
dots = {"t/..lmx": "(\n", "t/...lm2": "(\n", "t/..a.lm3": "(\n", "t/.lmx": "(\n", "t/a..lmx": "(\n", "t/.b.lmx": "(\n",
        "t/x.LMX": "(\n", "t/y.Lm2": "(\n", "t/z.lmx2": "(\n"}
case("leading_dots", files(dots), ["t", "--report", "r.json"])
case("lm2_dot_names", files({"t/..lm2": "c.x\n", "t/..b.lm2": "c.x\n"}), ["t", "t/..lm2", "--report", "r.json"])
case("dir_with_suffix", files({"t/x.lmx/y.lmx": "(\n", "t/x.lmx/z.txt": "(\n"}), ["t", "--report", "r.json"])
case("order", files({"t/B.lmx": "(\n", "t/a.lmx": "(\n", "t/a/z.lmx": "(\n", "t/a-b/z.lmx": "(\n",
                     "t/a.b/z.lmx": "(\n", "t/_x.lmx": "(\n", "t/Ярус.lmx": "(\n", "t/ёж.lmx": "(\n",
                     "t/Zeta/q.lmx": "(\n", "t/İ.lmx": "(\n", "t/i.lmx": "(\n"}), ["t", "--report", "r.json"])
text("crlf", b"a:\r\n    b:\r\n\r\n    c\r\n")
text("lone_cr", b"a:\r    (\r\r    c\r")
text("mixed_ends", b"(\r\n)\n(\r)\n\r\n x")
text("no_final", "a: (")
text("empty_file", "")
text("only_blank", "\n\n  \n\t\n")
text("bom", "\ufeff(\n    )\n")
for i, ch in enumerate(["\x0b", "\x0c", "\x1c", "\x1f", "\x85", "\xa0", "\u1680", "\u2028", "\u2029", "\u202f",
                        "\u3000", "\u200b", "\ufeff", "\u180e"]):
    text("space_%02d" % i, "a%sb\n%sc:\n    d%s\n%s\n    %se\n" % (ch, ch, ch, ch, ch))
text("backslash_cont", "a: \"x" + B + "\ny\"\n")
text("backslash_mid", "a: \"x" + B + "\" (\" b\n")
text("unterminated", "a: \"x\nb: 'y\n(\n")
text("triple", "a: \"\"\"x\"\"\"\nb: ''' \n")
text("backtick", "a: `x``y` (\nb: `open\n\n  (still`\n)\n")
text("backtick_backslash", "a: `x" + B + "` (\n")
text("hash", "a: \"#\" ( # )\nb )\n")
text("delims", "( [ { } ] )\n) ] }\n([{\n")
text("stack_repr", "(\n[\n{\n((\n")
text("equals", "===\n====  \t\n" + "=" * 80 + "\n" + "=" * 81 + "\n=== x\n==\n ===\n\"===\n===\n\"\n")
text("nul_bytes", b"a\x00\n\"\x00\n\x00\"\n`\x00\n\x00`\n")
text("indent", "a:\n  b\n\tc\n \td\n\xa0\xa0\xa0\xa0e\n     f\n    \t g\n")
text("dedent", "a:\n    b:\n        c:\n            d\n    e\n        f:\n            g\n---\n        h:\n            i\n    --- x\n            j\n    ---x\n            k\n    end: k\n            l\n    end : l\n            m\n    endx:\n            n\n    end\n            o\n    end\xa0: o\n")
text("after_blank", "a\n\n    b\n\n# c\n    d\n\n\"x\"\n")
text("tokens", "c.x c.c.y xc.z _c.w 9c.q c.1 c._ c.A éc.x .c.x c . x c.\n    c.x\n")
text("tokens_lm2", "c.x c.y\n", "t/a.lm2")
text("l2_region", "L2:\n    c.a\n        L2 :\n            c.b\n        c.c\n    c.d\nc.e\nL2x:\n    c.f\nL2\n    c.g\n    L2\xa0:\n        c.h\n\n    c.i\n")
text("comment_only_dedent", "a:\n    b:\n        c\n# x\n\"\"\n")
UTF = {"start": b"\xff", "cont": b"\xc3\x28", "trunc": b"\xe2\x82", "surrogate": b"\xed\xa0\x80",
       "overlong3": b"\xe0\x80\x80", "overlong2": b"\xc0\xaf", "high": b"\xf4\x90\x80\x80", "lonecont": b"\x80",
       "four_trunc": b"\xf0\x9f\x98", "three_bad_third": b"\xe2\x82\x28"}
for key, bad in UTF.items():
    text("utf_" + key, b"a: 1\n" + bad + b"\nz\n")
    text("utf_" + key + "_eof", b"abc" + bad)
for off in (8189, 8190, 8191, 8192, 8193, 16383, 16384, 65535, 65536, 70001):
    text("utf_valid_%d" % off, b"a" * off + "\u20ac\U0001f642".encode() + b"\n")
    text("utf_bad_%d" % off, b"a" * off + b"\xe2\x28\n")
    text("utf_start_%d" % off, b"a" * off + b"\xff" + b"b" * 10)
    text("utf_trunc_%d" % off, b"a" * off + b"\xf0\x9f")
text("crlf_split_8192", b"a" * 8191 + b"\r\n(\n")
text("big_lines", ("a (\n" * 3000) + ")\n" * 2999)
case("dup", files(BASE), ["t", "t", "T", "t/a.lmx", "t" + B + "a.lmx", "./t/./a.lmx", "T/A.LMX", "--report", "r.json"])
case("dup_first_spelling", files(BASE), ["T/A.LMX", "t", "--report", "r.json"])
case("trailing_slash", files(BASE), ["t/a.lmx/", "t//", "--report", "r.json"])
case("dotdot", files(BASE), ["t/../t/b.lm2", "--report", "r.json"])
case("abs_current", files(BASE), [".", "--report", "r.json"])
case("empty_arg", files(BASE), ["", "--report", "r.json"])
case("drive_relative", files(BASE), ["C:t", "--report", "r.json"])
case("missing", files(BASE), ["build/haiku-negative/missing.lm3", "--report", "r.json"])
case("missing_two", files(BASE), ["no", "t", "no/such file.lmx"])
case("under_file", files(BASE), ["t/a.lmx/x.lmx"])
case("quote_name", files(BASE), ["it's.lmx", "q\"x.lmx", "b'\"c.lmx", "--report", "r.json"])
case("bad_chars", files(BASE), ["a?b.lmx", "a*b", "a<b", "a|b", "a:b:c", "t/a:b", "--report", "r.json"])
case("odd_space_name", files(BASE), ["z\xa0z", "z\u200bz", "z\u3000z", "z\x7fz", "z\u00ad", "z\U0001f642", "--report", "r.json"])
case("control_name", files(BASE), ["z\tz", "z\nz", "z\x01z", "--report", "r.json"])
case("unc_missing", files(BASE), ["//localhost/lmx_no_share_z/x.lmx", "--report", "r.json"])
case("unc_backslash", files(BASE), [B + B + "localhost" + B + "lmx_no_share_z" + B + "y.lmx"])
case("no_files", files({"t/c.txt": "x"}), ["t", "--report", "r.json"])
case("hidden_dirs", files({"t/.git/a.lmx": "(\n", "t/.h/.i/b.lm3": "(\n"}), ["t", "--report", "r.json"])


def lock(d):
    f = open(d / "t/a.lmx", "r+b")
    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 4)
    return f


case("locked_region", files(BASE), ["t", "--report", "r.json"], hold=lock)


def junction(d):
    subprocess.run(["cmd", "/c", "mklink", "/J", str(d / "t" / "j"), str(d / "o")], check=True, capture_output=True)


case("junction", files({"t/a.lmx": "(\n", "o/b.lmx": "[\n"}, junction), ["t", "--report", "r.json"])
case("report_sub", files(BASE), ["t", "--report=sub/dir/r.json"])
case("report_space_sep", files(BASE), ["t", "--report", "my dir/r x.json"])
case("report_space_eq", files(BASE), ["t", "--report=my report.json"])
case("report_abbrev_space_eq", files(BASE), ["t", "--rep=my report.json"])
case("report_cyr", files(BASE), ["t", "--report=отчёт/п.json"])
case("report_empty", files(BASE), ["t", "--report="])
case("report_dir", files(BASE), ["t", "--report", "t"])
case("report_parent_file", files(BASE), ["t", "--report", "t/a.lmx/r.json"])
case("report_readonly", files(dict(BASE, **{"r.json": "old"}), lambda d: os.chmod(d / "r.json", stat.S_IREAD)),
     ["t", "--report", "r.json"])
case("report_twice", files(BASE), ["t", "--report", "r1.json", "--report", "r2.json"])
case("report_first", files(BASE), ["--report", "r.json", "t"])
case("report_middle", files(BASE), ["t", "--report", "r.json", "t/b.lm2"])
case("report_negative", files(BASE), ["t", "--report", "-1"])
case("report_negative_word", files(BASE), ["t", "--report", "-1x.json"])
for name, args in [
    ("args_none", []), ("help_short", ["-h"]), ("help_long", ["--help"]), ("help_abbrev", ["--he"]),
    ("help_after", ["t", "-h"]), ("help_x", ["-hx"]), ("help_eq", ["-h=1"]), ("help_dash", ["-h-x"]),
    ("help_empty_eq", ["-h="]), ("help_long_eq", ["--help=x"]), ("help_space", ["-h x"]),
    ("help_word", ["-help"]), ("report_noval", ["t", "--report"]), ("report_option_val", ["t", "--report", "-x"]),
    ("report_help_val", ["--report", "-h"]), ("report_dd_val", ["t", "--report", "--"]),
    ("abbrev_r", ["t", "--r", "r.json"]), ("unknown_long", ["--x", "t"]), ("unknown_after", ["t", "--x"]),
    ("unknown_mid", ["t", "--x", "t/b.lm2"]), ("unknown_two", ["-x", "-y", "t"]), ("unknown_only", ["-x"]),
    ("extra_positional", ["t", "--report", "r.json", "t", "t/b.lm2"]), ("dd_first", ["--", "t"]),
    ("dd_after", ["t", "--", "--report"]), ("dd_twice", ["--", "--", "t"]), ("dd_only", ["--"]),
    ("dd_dash_path", ["--", "-x"]), ("negative", ["-1"]), ("negative_word", ["-1abc"]), ("negative_dot", ["-.5x"]),
    ("dash_space", ["- x"]), ("short_space", ["-x y"]), ("long_space", ["--my file"]),
    ("help_prefix_space", ["--help me"]), ("dd_eq", ["--=x", "t"]), ("single_dash", ["-"]),
    ("dash_report", ["t", "-report", "r"]), ("triple_dash", ["---", "t"]), ("long_unknown_eq", ["--zz=1", "t"]),
]:
    case(name, files(BASE), args)


def lock_at(rel, offset, count):
    def go(d):
        f = open(d / rel, "r+b")
        f.seek(offset)
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, count)
        f.seek(offset)

        class Held:
            def close(self_inner):
                f.seek(offset)
                msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, count)
                f.close()

        return Held()
    return go


LONG = {"t/a.lmx": b"a: 1\n" * 8000, "t/b.lm2": "(\n"}
case("lock_start", files(LONG), ["t", "--report", "r.json"], hold=lock_at("t/a.lmx", 0, 2))
case("lock_second_block", files(LONG), ["t", "--report", "r.json"], hold=lock_at("t/a.lmx", 12000, 2))
case("lock_last_block", files(LONG), ["t", "--report", "r.json"], hold=lock_at("t/a.lmx", 39998, 2))
case("lock_past_end", files(LONG), ["t", "--report", "r.json"], hold=lock_at("t/a.lmx", 50000, 2))
case("decode_before_lock", files({"t/a.lmx": b"\xff" + b"a\n" * 20000}), ["t"], hold=lock_at("t/a.lmx", 20000, 2))
case("lock_before_decode", files({"t/a.lmx": b"a\n" * 20000 + b"\xff"}), ["t"], hold=lock_at("t/a.lmx", 9000, 2))
for name, args in [
    ("help_hh", ["-hh"]), ("help_hh_eq", ["-hh=1"]), ("help_hh_dash", ["-hh-"]), ("help_hxh", ["-hxh-"]),
    ("help_long_empty", ["--help="]), ("help_abbrev_eq", ["--h=x"]), ("dd_bare_eq", ["--="]),
    ("report_dd", ["--report", "--", "t"]), ("report_help_space", ["--report", "-h x", "t"]),
    ("report_empty_next", ["--report=", "t"]), ("report_dash", ["t", "--report", "-"]),
    ("report_negdot", ["t", "--r", "-.5"]), ("help_then_ambiguous", ["-h", "--="]),
    ("ambiguous_then_help", ["--=", "-h"]), ("help_quote_value", ["-h=a'b"]), ("unknown_eq_space", ["-q=a b", "t"]),
]:
    case(name, files(BASE), args)
B2 = B + B
PATHS = ["//localhost", "//localhost/", "//localhost/lmx_no_share_z", "//localhost/lmx_no_share_z/",
         B2 + "?" + B + "C:" + B + "lmx_no_such_dir_z" + B + "x.lmx", B2 + "." + B + "lmx_no_device_z",
         "C:" + B + "lmx_no_such_dir_z" + B + "." + B + "y.lmx", B + "lmx_no_such_dir_z" + B + ".." + B + "z.lmx",
         "C:lmx_no_such_dir_z", "/lmx_no_such_dir_z//./a/", "1:lmx", "?:x", "ab:c", "a::b", ".lmx_no", "a" + B + B + "b",
         "x. ", "x ", "nul.lmx", "t/NUL"]
for i, p in enumerate(PATHS):
    case("path_%02d" % i, files(BASE), [p, "--report", "r.json"])
case("sigma_names", files({"t/ΑΣ.lmx": "(\n", "t/ασ.lmx2": "x\n", "t/ατ.lmx": "(\n"}),
     ["t", "--report", "r.json"])
case("self_source", lambda d: shutil.copy2(M.parent / "p04-selfcheck/docs/core_catalog/tools/check_lmx_sources.lm2",
                                           d / "s.lm2"), ["s.lm2", "--report", "r.json"])


def snapshot(d):
    out = {}
    for base, dirs, names in os.walk(d):
        rel = Path(base).relative_to(d)
        if rel == Path("docs") or Path("docs") in rel.parents:
            if base.endswith("tools"):
                continue
        for n in names:
            p = Path(base) / n
            if p.name.startswith("check_lmx_sources."):
                continue
            try:
                out[(rel / n).as_posix()] = p.read_bytes()
            except OSError as e:
                out[(rel / n).as_posix()] = b"<unreadable>"
    return out


def mask(b):
    return b.replace(b"check_lmx_sources.exe", b"PROG").replace(b"check_lmx_sources.py", b"PROG")


def run(side, d, args):
    env = {k: v for k, v in os.environ.items() if k.upper() != "COLUMNS"}
    if side == "new":
        exe = d / TOOLS / "check_lmx_sources.exe"
        return subprocess.run([(TOOLS / "check_lmx_sources.exe").as_posix(), *args], executable=str(exe), cwd=d,
                              capture_output=True, timeout=300, env=env)
    return subprocess.run([sys.executable, "-X", "utf8", "-B", (TOOLS / "check_lmx_sources.py").as_posix(), *args],
                          cwd=d, capture_output=True, timeout=300, env=env)


def compare(name, setup, args, hold):
    res = {}
    for side in ("old", "new"):
        d = M / name / side
        (d / TOOLS).mkdir(parents=True)
        shutil.copy2(REF, d / TOOLS / "check_lmx_sources.py")
        shutil.copy2(EXE, d / TOOLS / "check_lmx_sources.exe")
        setup(d)
        held = hold(d) if hold else None
        try:
            r = run(side, d, args)
        finally:
            if held:
                held.close()
        res[side] = (r.returncode, mask(r.stdout), snapshot(d), r.stderr)
        (M / name / (side + ".stdout")).write_bytes(r.stdout)
        (M / name / (side + ".stderr")).write_bytes(r.stderr)
    o, n = res["old"], res["new"]
    diffs = [w for w, same in (("rc", o[0] == n[0]), ("stdout", o[1] == n[1]), ("files", o[2] == n[2])) if not same]
    if o[0] == 2 and mask(o[3]) != mask(n[3]):
        diffs.append("usage-error-text")
    return diffs, o, n


only = sys.argv[5:]
bad = []
count = 0
for name, setup, args, hold in CASES:
    if only and name not in only:
        continue
    count += 1
    diffs, o, n = compare(name, setup, args, hold)
    if diffs:
        bad.append(name)
        ol = (o[1] or o[3].strip().split(b"\n")[-1])[:230]
        nl = (n[1] or n[3].strip().split(b"\n")[-1])[:230]
        print(f"{name:24} rc {o[0]}|{n[0]} DIFF {' '.join(diffs)}")
        first = next((i for i, (a, b) in enumerate(zip(o[1], n[1])) if a != b), 0)
        if o[1] and n[1] and first > 150:
            ol, nl = o[1][first - 80:first + 150], n[1][first - 80:first + 150]
        print("      old:", ol)
        print("      new:", nl)
if not only:
    count += 1
    diffs, o, n = compare("full_catalog", lambda d: shutil.copytree(FULL, d / "docs/core_catalog", dirs_exist_ok=True,
                          ignore=shutil.ignore_patterns("check_lmx_sources.*")),
                          ["docs/core_catalog", "--report", "r.json"], None)
    print("full_catalog rc", o[0], n[0], "stdout", len(o[1]), len(n[1]), "report",
          len(o[2].get("r.json", b"")), diffs or "SAME")
    if diffs:
        bad.append("full_catalog")
print("cases", count, "different", len(bad))
print(bad)
