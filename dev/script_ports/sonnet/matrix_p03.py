"""Throwaway acceptance comparison for queue item 3: the Python host oracle against the port on copied inputs."""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

M = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
TEMPLATE = M / "template"
PKG = Path("docs/com.mtk.map")
REPORT = PKG / "validation/p0_host_report.json"
EXPECT = Path("tests/parser/current/expectations.json")
CUR = Path("tests/parser/current")
NAME = "string_mark_empty.lmx"
STAMP = re.compile(rb'"generated_utc": "([^"]*)"')
FORMAT = re.compile(rb"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d{6})?\+00:00$")
# An accepted difference: the report names the runtime that produced it.
RUNTIME = re.compile(rb'"runtime": "[^"]*"')


def raw_expect(fn):
    def go(d):
        p = d / EXPECT
        before = p.read_bytes()
        after = fn(before)
        assert after != before
        p.write_bytes(after)
    return go


def rows(fn):
    def go(d):
        p = d / EXPECT
        data = json.loads(p.read_text(encoding="utf-8"))
        fn(data, d)
        p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return go


def entry(data, name=NAME):
    return [x for x in data if x["path"].endswith("/" + name)][0]


def stdout_of(value):
    def fn(data, d):
        entry(data)["stdout_exact"] = value
    return rows(fn)


def path_of(value):
    def fn(data, d):
        entry(data)["path"] = value
    return rows(fn)


def duplicate(dirname, body, extra=None):
    def fn(data, d):
        old = entry(data)
        new = dict(old, path=dirname + "/" + NAME)
        if extra:
            new.update(extra)
        if body is not None:
            (d / dirname).mkdir(parents=True, exist_ok=True)
            (d / dirname / NAME).write_bytes(body)
        data.append(new)
    return rows(fn)


def fixture(fn, name=NAME):
    def go(d):
        p = d / CUR / name
        p.write_bytes(fn(p.read_bytes()))
    return go


def head(prefix):
    return raw_expect(lambda b: b.replace(b"[", b"[" + prefix, 1))


GOOD = b'"a{}b"'
cases = [
    ("ok", None),
    ("queue_refusal", rows(lambda data, d: entry(data).__setitem__(
        "stdout_exact", entry(data)["stdout_exact"].replace("MIX at 2", "MIX at 3")))),
    ("dup_later_wins_good", duplicate("tests/other", b"x " + GOOD)),
    ("dup_later_wins_bad", duplicate("tests/other", b"no token")),
    ("dup_later_missing", duplicate("tests/nowhere", None)),
    ("dup_nul_dir", duplicate("tests/parser/current", None, {"path": "x\u0000y/" + NAME})),
    ("dup_nul_in_name", duplicate("tests/parser/current", None, {"path": "x/" + NAME + "\u0000z"})),
    ("name_case", path_of("tests/parser/current/String_Mark_Empty.lmx")),
    ("path_dots", path_of("./tests//parser/./current/../current/" + NAME)),
    ("path_backslash", path_of("tests\\parser\\current\\" + NAME)),
    ("path_trailing", path_of("tests/parser/current/" + NAME + "/")),
    ("path_trailing_dot", path_of("tests/parser/current/" + NAME + "/.")),
    ("path_dir", path_of("tests/parser/" + NAME)),
    ("path_empty", path_of("")),
    ("path_number", rows(lambda data, d: data.append({"path": 5}))),
    ("path_null_unrelated", rows(lambda data, d: data.append({"path": None}))),
    ("path_missing_unrelated", rows(lambda data, d: data.append({"stdout_exact": ""}))),
    ("entry_string", rows(lambda data, d: data.append("x"))),
    ("entry_array", rows(lambda data, d: data.append(["path"]))),
    ("entry_empty_object", rows(lambda data, d: data.append({}))),
    ("empty_array", raw_expect(lambda b: b"[]")),
    ("empty_object", raw_expect(lambda b: b"{}")),
    ("top_string", raw_expect(lambda b: b'""')),
    ("top_object", raw_expect(lambda b: b'{"path": 1}')),
    ("empty_file", raw_expect(lambda b: b"")),
    ("trailing_comma", raw_expect(lambda b: b.rstrip()[:-1] + b",]")),
    ("trailing_text", raw_expect(lambda b: b + b"x")),
    ("trailing_second", raw_expect(lambda b: b + b"[]")),
    ("deep_syntax_error", head(b'{"path": "q", "other": {"a": [tru]}},')),
    ("missing_comma", head(b'{"path": "q" "b": 1},')),
    ("control_in_string", head(b'{"path": "q\x01"},')),
    ("bad_escape", head(b'{"path": "q\\x"},')),
    ("leading_zero_number", head(b'{"path": "q", "n": 01},')),
    ("nan_infinity", head(b'{"path": "q", "n": [NaN, Infinity, -Infinity, 1e999, -0, 1.5E+3]},')),
    ("lone_surrogate_unused", head(b'{"path": "q", "other": "\\ud800"},')),
    ("surrogate_pair_path", head(b'{"path": "\\ud83d\\ude42/q"},')),
    ("escaped_path", raw_expect(lambda b: b.replace(
        b"tests/parser/current/" + NAME.encode(), b"tests\\/parser\\/curren\\u0074\\/" + NAME.encode()))),
    ("duplicate_keys", head(b'{"path": 5, "path": "q"},')),
    ("bom", raw_expect(lambda b: b"\xef\xbb\xbf" + b)),
    ("bad_utf8", head(b'{"path": "q", "other": "\xff"},')),
    ("bad_utf8_overlong", head(b'{"path": "q\xc0\xaf"},')),
    ("crlf_expect", raw_expect(lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n") + b" ")),
    ("no_expect", lambda d: (d / EXPECT).unlink()),
    ("stdout_absent", rows(lambda data, d: entry(data).pop("stdout_exact"))),
    ("stdout_number", stdout_of(2)),
    ("stdout_empty", stdout_of("")),
    ("mix_second_right", stdout_of("MIX at 3\nMIX at 2\n")),
    ("mix_first_right", stdout_of("MIX at 2\nMIX at 3\n")),
    ("mix_nonnumber_first", stdout_of("MIX at x MIX at  2 MIX at 2")),
    ("mix_zeros", stdout_of("MIX at 0002")),
    ("mix_longer", stdout_of("MIX at 20")),
    ("mix_huge", stdout_of("MIX at " + "9" * 40)),
    ("mix_huge_zeros", stdout_of("MIX at " + "0" * 40 + "2")),
    ("mix_arabic", stdout_of("MIX at \u0662")),
    ("mix_mixed_digits", stdout_of("MIX at \u06600\U0001d7d0")),
    ("mix_superscript", stdout_of("MIX at \u00b2")),
    ("mix_end", stdout_of("MIX at ")),
    ("mix_nul", stdout_of("a\u0000MIX at 2")),
    ("mix_minus", stdout_of("MIX at -2")),
    ("fixture_crlf", fixture(lambda b: b.replace(b"\n", b"\r\n"))),
    ("fixture_bom", fixture(lambda b: b"\xef\xbb\xbf" + b)),
    ("fixture_nul", fixture(lambda b: b"\x00" + b)),
    ("fixture_empty", fixture(lambda b: b"")),
    ("fixture_no_token", fixture(lambda b: b.replace(b"{}", b"{ }"))),
    ("fixture_token_split_cr", fixture(lambda b: GOOD[:3] + b"\r" + GOOD[3:])),
    ("fixture_bad_utf8", fixture(lambda b: b + b"\xff")),
    ("fixture_surrogate_utf8", fixture(lambda b: b + b"\xed\xa0\x80")),
    ("fixture_missing", lambda d: (d / CUR / NAME).unlink()),
    ("fixture_last_bad", fixture(lambda b: b"", "string_mark_backslash_brace.lmx")),
    ("report_absent", lambda d: (d / REPORT).unlink()),
    ("report_readonly", lambda d: os.chmod(d / REPORT, stat.S_IREAD)),
    ("report_is_dir", lambda d: ((d / REPORT).unlink(), (d / REPORT).mkdir())),
    ("dup_nul_first", duplicate("tests/parser/current", None, {"path": "\u0000/x/" + NAME})),
    ("path_only_nul", rows(lambda data, d: data.append({"path": "\u0000"}))),
    ("path_nul_unused", rows(lambda data, d: data.append({"path": "a\u0000b/c\u0000"}))),
    ("report_path_cyrillic", duplicate("tests/кириллица 'q' {x}", b"y " + GOOD)),
    ("report_path_special", duplicate("tests/d\u007f  \U0001f642", GOOD)),
    ("report_path_backslashes", duplicate("tests\\other", None, {"path": "tests\\parser\\.\\current\\" + NAME})),
]


def run(side, d):
    if side == "new":
        shutil.copy2(EXE, d / PKG / "validation/p0_host_oracle.exe")
        exe = d / PKG / "validation/p0_host_oracle.exe"
        return subprocess.run([(PKG / "validation/p0_host_oracle.exe").as_posix()], executable=str(exe), cwd=d,
                              capture_output=True, timeout=300)
    return subprocess.run([sys.executable, "-X", "utf8", "-B", (PKG / "validation/p0_host_oracle.py").as_posix()],
                          cwd=d, capture_output=True, timeout=300)


def report_of(d):
    p = d / REPORT
    return p.read_bytes() if p.is_file() else b"<no file>"


def masked(report):
    return RUNTIME.sub(b'"runtime": "R"', STAMP.sub(b'"generated_utc": "T"', report))


only = sys.argv[3:] and sys.argv[3] != "forms" and sys.argv[3:]
bad = []
count = 0
for name, mut in cases:
    if only and name not in only:
        continue
    count += 1
    res = {}
    for side in ("old", "new"):
        d = M / name / side
        shutil.copytree(TEMPLATE, d)
        if mut:
            mut(d)
        before = report_of(d)
        r = run(side, d)
        report = report_of(d)
        stamp = STAMP.search(report)
        res[side] = (r.returncode, r.stdout, masked(report), stamp.group(1) if stamp else b"", r.stderr,
                     report == before)
        (M / name / (side + ".stdout")).write_bytes(r.stdout)
        (M / name / (side + ".stderr")).write_bytes(r.stderr)
    o, n = res["old"], res["new"]
    diffs = [w for w, same in (("rc", o[0] == n[0]), ("stdout", o[1] == n[1]), ("report", o[2] == n[2]),
                               ("report-touched", o[5] == n[5])) if not same]
    if n[0] == 0 and not FORMAT.match(n[3]):
        diffs.append("stamp-format")
    verdict = "SAME" if not diffs else "DIFF " + " ".join(diffs)
    note = ""
    if o[0] != 0 or n[0] != 0:
        note = "  old=%s | new=%s" % ((o[4].strip().split(b"\n") or [b""])[-1][:70], n[4].strip()[:70])
    print(f"{name:24} rc {o[0]}|{n[0]} out {len(o[1]):>4}|{len(n[1]):<4} {verdict}{note}")
    if diffs:
        bad.append(name)
if sys.argv[3:] == ["forms"]:
    odd = M / "каталог с пробелом"
    shutil.copytree(TEMPLATE, odd)
    shutil.copy2(EXE, odd / PKG / "validation/p0_host_oracle.exe")
    exe = odd / PKG / "validation/p0_host_oracle.exe"
    want = masked(report_of(M / "ok" / "old"))
    for label, argv0, cwd in (("full-path-other-cwd", str(exe), M), ("bare-name-other-cwd", "p0_host_oracle.exe", M),
                              ("no-extension", "p0_host_oracle", exe.parent)):
        r = subprocess.run([argv0, "ignored"], executable=str(exe), cwd=cwd, capture_output=True, timeout=300)
        print(label, "rc", r.returncode, "stdout", len(r.stdout), "report-equals-reference", masked(report_of(odd)) == want)
if not only:
    line = RUNTIME.search(report_of(M / "ok" / "new"))
    print("runtime of ok (new):", line.group(0).decode())
    print("new stamp of ok:", STAMP.search(report_of(M / "ok" / "new")).group(1).decode())
print("cases", count, "different", len(bad), bad)
