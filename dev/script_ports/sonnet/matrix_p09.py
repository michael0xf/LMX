"""Throwaway acceptance comparison for queue item 9: the registration script against the port on copied trees."""
import msvcrt
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
TEMPLATE = Path(sys.argv[3]).resolve()
NAME = "register_expression_slices_examples"
SPEC = Path("docs/spec")
EX = SPEC / "examples/expression_slices"
CAT = EX / "doc_examples"
VAL = SPEC / "validation/expression_slices_examples_20261127.json"
OLD_LINE = ("`python spec/tools/%s.py`" % NAME).encode()
NEW_LINE = ("`spec/tools/%s.exe`" % NAME).encode()
BEGIN = b"<!-- generated-source-blocks:start -->"
CASES = []


def case(name, mutate, *runs, hold=None):
    CASES.append((name, mutate, list(runs) or [["--check"], [], ["--check"]], hold))


def edit(rel, fn):
    def go(d):
        p = d / rel
        before = p.read_bytes()
        after = fn(before)
        assert after != before, rel
        p.write_bytes(after)
    return go


def put(rel, data):
    def go(d):
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    return go


def drop(rel):
    return lambda d: (d / rel).unlink()


def both(*steps):
    def go(d):
        for s in steps:
            s(d)
    return go


def to_dir(rel):
    def go(d):
        p = d / rel
        if p.exists():
            p.unlink()
        p.mkdir(parents=True)
    return go


def readonly(rel):
    def go(d):
        (d / rel).write_bytes(b"old\n")
        os.chmod(d / rel, stat.S_IREAD)
    return go


def rename(rel, new):
    def go(d):
        p = d / rel
        os.rename(p, p.with_name("zz_tmp"))
        os.rename(p.with_name("zz_tmp"), p.with_name(new))
    return go


S1 = EX / "001_author_slices.lm3"
S5 = EX / "005_overlap_reverse.lm3"
S10 = EX / "010_slice_zero_step.lm3"
INDEX = CAT / "index.tsv"
README = EX / "README.md"
case("clean", lambda d: None)
case("index_damaged", edit(INDEX, lambda b: b + b"x\n"))
case("index_missing", drop(INDEX))
case("catalog_missing", lambda d: shutil.rmtree(d / CAT))
case("validation_missing", drop(VAL))
case("validation_dir_missing", lambda d: shutil.rmtree(d / VAL.parent))
case("src_copy_damaged", edit(CAT / "src/expression_slices__001_author_slices.lm3", lambda b: b + b"x"))
case("readme_no_marker", edit(README, lambda b: b.split(BEGIN)[0]))
case("readme_text_after", edit(README, lambda b: b + b"tail\n"))
case("readme_two_markers", edit(README, lambda b: b + BEGIN + b"\nmore\n"))
case("readme_only_marker", put(README, BEGIN))
case("readme_empty", put(README, b""))
case("readme_bom", edit(README, lambda b: b"\xef\xbb\xbf" + b))
case("readme_crlf", edit(README, lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n") + b"\r"))
for key, ws in [("nbsp", " "), ("u2028", " "), ("fs", "\x1c"), ("x85", "\x85"), ("ideo", "　"),
                ("vt_ff", "\x0b\x0c"), ("zwsp", "​")]:
    case("readme_tail_" + key, edit(README, lambda b, ws=ws: b.split(BEGIN)[0] + ws.encode() + b"\n\n" + BEGIN))
for key, sep in [("ff", "\x0c"), ("u2028", " "), ("fs", "\x1c"), ("x85", "\x85"), ("cr", "\r")]:
    case("readme_sep_" + key, edit(README, lambda b, sep=sep: b"a" + sep.encode() + b"b\n" + b))
    case("source_sep_" + key, edit(S1, lambda b, sep=sep: b + b"# a" + sep.encode() + b"b\n"))
case("source_crlf", edit(S1, lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")))
case("source_no_final", edit(S1, lambda b: b.rstrip(b"\r\n")))
case("source_many_final", edit(S1, lambda b: b + b"\n\n\r\n\r"))
case("source_trailing_space", edit(S1, lambda b: b + b"   \t\n \n"))
case("source_empty", put(S1, b""))
case("source_bom", edit(S1, lambda b: b"\xef\xbb\xbf" + b))
case("source_nul", edit(S1, lambda b: b + b"a\x00b\n"))
case("source_nul_end", edit(S10, lambda b: b + b"\x00\n"))
case("readme_nul", edit(README, lambda b: b"a\x00b\n" + b))
case("source_bad_utf8", edit(S1, lambda b: b + b"\xff\n"))
case("readme_bad_utf8", edit(README, lambda b: b"\xff\n" + b))
case("output_bad_utf8", edit(INDEX, lambda b: b + b"\xff\n"))
case("output_crlf", edit(INDEX, lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")))
case("output_lone_cr", edit(INDEX, lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r")))
case("output_bom", edit(INDEX, lambda b: b"\xef\xbb\xbf" + b))
case("output_nul", edit(INDEX, lambda b: b + b"\x00"))
case("source_missing", drop(S5))
case("source_missing_first", drop(S1))
case("source_missing_last", drop(S10))
case("source_extra", put(EX / "011_extra.lm3", b"x\n"))
case("source_extra_first", put(EX / "000_extra.lm3", b"x\n"))
case("source_hidden", put(EX / ".h.lm3", b"x\n"))
case("source_upper_ext", rename(S1, "001_author_slices.LM3"))
case("source_extra_upper", put(EX / "011_extra.LM3", b"x\n"))
case("source_upper_name", rename(S1, "001_AUTHOR_SLICES.lm3"))
case("source_dir", to_dir(EX / "011_dir.lm3"))
case("no_sources", lambda d: [p.unlink() for p in sorted((d / EX).glob("*.lm3"))])
case("examples_missing", lambda d: shutil.rmtree(d / EX))
case("readme_missing", drop(README))
case("readme_is_dir", to_dir(README))
case("index_is_dir", to_dir(INDEX))
case("catalog_is_file", both(lambda d: shutil.rmtree(d / CAT), put(CAT, b"x")))
case("index_readonly", readonly(INDEX), [], ["--check"])


def lock(rel):
    def go(d):
        f = open(d / rel, "r+b")
        msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 3)

        class Held:
            def close(self):
                f.seek(0)
                msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 3)
                f.close()

        return Held()
    return go


case("locked_index", edit(INDEX, lambda b: b + b"x\n"), ["--check"], [], hold=lock(INDEX))
case("locked_source", lambda d: None, ["--check"], [], hold=lock(S1))
case("locked_readme", lambda d: None, ["--check"], [], hold=lock(README))
for i, args in enumerate([["-h"], ["--help"], ["--h"], ["--he"], ["--c"], ["--ch"], ["--che"], ["--chec"],
                          ["--check"], ["--checkq"], ["--checkX"], ["--checks"], ["--cheq"], ["--check=1"],
                          ["--che=1"], ["--c="], ["--check="], ["--help=x"], ["--h=x"], ["-hx"], ["-h=1"], ["-h="],
                          ["-h-x"], ["-hh"], ["-help"], ["-c"], ["-5"], [""], ["x"], ["--"], ["--", "x"],
                          ["--check", "--"], ["--", "--check"], ["--=x"], ["--="], ["--bogus", "-h"],
                          ["-h", "--bogus"], ["--check", "--check"], ["- h"], ["-h x"], ["--check x"],
                          ["--check", "x"], ["x", "--help"], ["---check"], ["--bogus"], ["a b", "--chec"]]):
    case("args_%02d %s" % (i, " ".join(a.encode("unicode_escape").decode() for a in args).replace("=", "_eq_")
                           .replace("*", "")), edit(INDEX, lambda b: b + b"x\n"), args)


PLACES = CAT / "places.tsv"
for key, bad in [("surrogate", b"\xed\xa0\x80"), ("overlong", b"\xc0\xaf"), ("e0", b"\xe0\x80\x80"), ("trunc", b"\xe2\x82"),
                 ("high", b"\xf4\x90\x80\x80"), ("cont", b"\x80"), ("f5", b"\xf5\x80\x80\x80"), ("good4", b"\xf0\x9f\x99\x82")]:
    case("utf_source_" + key, edit(S10, lambda b, bad=bad: b + bad), ["--check"], [])
    case("utf_output_" + key, edit(PLACES, lambda b, bad=bad: b + bad), ["--check"], [])
case("partial_write_bad_utf8", both(edit(INDEX, lambda b: b + b"x\n"), edit(PLACES, lambda b: b + b"\xff"),
                                    edit(VAL, lambda b: b + b"x"), drop(CAT / "README.md")), [], ["--check"])
case("partial_write_dir", both(edit(README, lambda b: b.split(BEGIN)[0]), to_dir(PLACES),
                               edit(INDEX, lambda b: b + b"x\n")), [], ["--check"])
case("partial_write_readonly", both(edit(INDEX, lambda b: b + b"x\n"), readonly(PLACES), edit(VAL, lambda b: b + b"x")),
     [], ["--check"])
case("write_locked_places", both(edit(INDEX, lambda b: b + b"x\n"), edit(PLACES, lambda b: b + b"x\n")), [],
     hold=lock(PLACES))
case("large_source", edit(S1, lambda b: b + b"# pad\n" * 4000 + "ё".encode() * 3000 + b"\n"))
for i, args in enumerate([["-x"], ["-x", "-h"], ["--check", "-h"], ["--x=1", "-h"], ["--che", "-h"], ["-h=1", "--check"],
                          ["--check=1", "-h"], ["-h", "--check=1"], ["--chec=", "--help"], ["--=x", "-h"],
                          ["-h", "--=x"], ["--", "-h"], ["-h", "--"], ["--check", "--", "--check"], ["-1x"], ["-.5"],
                          ["--check=a b"], ["--bo gus"], ["-hh=1"], ["-hhx"], ["-h-"]]):
    case("more_%02d %s" % (i, " ".join(args).replace("=", "_eq_")), edit(INDEX, lambda b: b + b"x\n"), args)


def snapshot(d):
    out = {}
    for base, dirs, names in os.walk(d / "docs"):
        rel = Path(base).relative_to(d)
        if rel == SPEC / "tools":
            continue
        for n in dirs:
            out[(rel / n).as_posix() + "/"] = b""
        for n in names:
            try:
                out[(rel / n).as_posix()] = (Path(base) / n).read_bytes().replace(OLD_LINE, b"PROG").replace(NEW_LINE, b"PROG")
            except OSError:
                out[(rel / n).as_posix()] = b"<unreadable>"
    return out


def mask(b):
    return b.replace((NAME + ".exe").encode(), b"PROG").replace((NAME + ".py").encode(), b"PROG")


def run(side, d, args):
    env = {k: v for k, v in os.environ.items() if k.upper() != "COLUMNS"}
    if side == "new":
        exe = d / SPEC / "tools" / (NAME + ".exe")
        return subprocess.run([(SPEC / "tools" / (NAME + ".exe")).as_posix(), *args], executable=str(exe), cwd=d,
                              capture_output=True, timeout=120, env=env)
    return subprocess.run([sys.executable, "-X", "utf8", "-B", (SPEC / "tools" / (NAME + ".py")).as_posix(), *args],
                          cwd=d, capture_output=True, timeout=120, env=env)


only = sys.argv[4:]
bad = []
count = 0
for index, (name, mutate, runs, hold) in enumerate(CASES):
    if only and name not in only:
        continue
    count += 1
    res = {}
    for side in ("old", "new"):
        d = M / ("c%03d" % index) / side
        shutil.copytree(TEMPLATE, d)
        shutil.copy2(EXE, d / SPEC / "tools" / (NAME + ".exe"))
        if side == "new":
            # the state after the substitution: the catalogue README names the program
            p = d / CAT / "README.md"
            p.write_bytes(p.read_bytes().replace(OLD_LINE, NEW_LINE))
        mutate(d)
        steps = []
        for args in runs:
            held = hold(d) if hold else None
            try:
                r = run(side, d, args)
            finally:
                if held:
                    held.close()
            steps.append((r.returncode, mask(r.stdout), mask(r.stderr) if r.returncode == 2 else b"", r.stderr,
                          snapshot(d)))
        res[side] = steps
    diffs = []
    for number, (o, n) in enumerate(zip(res["old"], res["new"])):
        part = [w for w, same in (("rc", o[0] == n[0]), ("stdout", o[1] == n[1]), ("usage", o[2] == n[2]),
                                  ("files", o[4] == n[4])) if not same]
        if part:
            files = sorted(k for k in set(o[4]) | set(n[4]) if o[4].get(k) != n[4].get(k))
            diffs.append((number, runs[number], part, o, n, files))
    if diffs:
        bad.append(name)
        number, args, part, o, n, files = diffs[0]
        print(f"{name:26} run{number} {args} rc {o[0]}|{n[0]} DIFF {' '.join(part)} ({len(diffs)} runs)")
        print("      old:", (o[1] or o[3].strip().split(b"\n")[-1])[:200])
        print("      new:", (n[1] or n[3].strip().split(b"\n")[-1])[:200])
        if files:
            print("      files:", files[:3])
print("cases", count, "different", len(bad))
print(bad)
