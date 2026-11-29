"""Throwaway acceptance comparison for queue item 5: the operator depth registration against the port."""
import json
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
NAME = "register_operator_depth_examples"
SPEC = Path("docs/spec")
EX = SPEC / "examples/operator_depth"
CAT = EX / "doc_examples"
VAL = SPEC / "validation/operator_depth_examples_20261127.json"
CASES_JSON = EX / "cases.json"
README = EX / "README.md"
OLD_LINE = ("`python spec/tools/%s.py`" % NAME).encode()
NEW_LINE = ("`spec/tools/%s.exe`" % NAME).encode()
BEGIN = b"<!-- generated-source-blocks:start -->"
B = chr(92)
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
        p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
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


def data_case(name, fn, extra=None):
    """A case that rewrites cases.json from its parsed value."""
    def go(d):
        p = d / CASES_JSON
        v = json.loads(p.read_text(encoding="utf-8"))
        v = fn(v, d) or v
        p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    case(name, both(go, extra) if extra else go)


def text_case(name, old, new, count=1):
    def fn(b):
        assert old.encode() in b, old
        return b.replace(old.encode(), new.encode(), count)
    case(name, edit(CASES_JSON, fn))


def first(v):
    return v["positive"][0]


def setk(key, value):
    def fn(v, d):
        first(v)[key] = value
    return fn


case("clean", lambda d: None)
case("index_damaged", edit(CAT / "index.tsv", lambda b: b + b"x\n"))
case("outputs_missing", lambda d: shutil.rmtree(d / CAT))
case("validation_missing", drop(VAL))
case("validation_damaged", edit(VAL, lambda b: b + b"x"))
case("source_missing", lambda d: sorted((d / EX).glob("*.lm3"))[2].unlink())
case("cases_missing", drop(CASES_JSON))
case("cases_bad_utf8", edit(CASES_JSON, lambda b: b + b"\xff"))
case("cases_bom", edit(CASES_JSON, lambda b: b"\xef\xbb\xbf" + b))
case("cases_crlf", edit(CASES_JSON, lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")))
case("cases_lone_cr", edit(CASES_JSON, lambda b: b.replace(b"\r\n", b"\n").replace(b"\n", b"\r")))
case("cases_trailing_comma", edit(CASES_JSON, lambda b: b.rstrip()[:-1] + b",}"))
case("cases_extra_data", edit(CASES_JSON, lambda b: b + b"{}"))
case("cases_empty_file", edit(CASES_JSON, lambda b: b""))
for key, raw in [("array", "[]"), ("string", '"x"'), ("number", "1"), ("null", "null")]:
    case("top_" + key, edit(CASES_JSON, lambda b, raw=raw: raw.encode()))
data_case("positive_empty", lambda v, d: v.__setitem__("positive", []))
data_case("positive_object", lambda v, d: v.__setitem__("positive", {}))
data_case("positive_string", lambda v, d: v.__setitem__("positive", ""))
data_case("positive_object_full", lambda v, d: v.__setitem__("positive", {"a": 1}))
data_case("positive_null", lambda v, d: v.__setitem__("positive", None))
data_case("positive_number", lambda v, d: v.__setitem__("positive", 0))
data_case("positive_absent", lambda v, d: v.pop("positive") and None)
data_case("negative_absent", lambda v, d: v.pop("negative") and None)
data_case("negative_null", lambda v, d: v.__setitem__("negative", None))
data_case("negative_empty_list", lambda v, d: v.__setitem__("negative", []))
data_case("negative_empty_object", lambda v, d: v.__setitem__("negative", {}))
data_case("negative_scalar", lambda v, d: v.__setitem__("negative", "a\tb\u0001\u007f\u2028\"" + B))
data_case("negative_nested", lambda v, d: v.__setitem__("negative", [[], {}, [{}], {"a": []}, [[[1]]], True, False, None]))
data_case("positive_reversed", lambda v, d: v["positive"].reverse())
data_case("positive_one", lambda v, d: v.__setitem__("positive", v["positive"][:1]))
data_case("positive_scalar_element", lambda v, d: v["positive"].append(1))
data_case("positive_string_element", lambda v, d: v["positive"].append("x"))
data_case("dup_id", lambda v, d: v["positive"][1].__setitem__("id", first(v)["id"]))
data_case("dup_case", lambda v, d: v["positive"].append(dict(first(v))))
data_case("dup_source", lambda v, d: v["positive"][1].__setitem__("source", first(v)["source"]))
for key in ("id", "source", "note_ru"):
    data_case("no_" + key, lambda v, d, key=key: first(v).pop(key) and None)
    data_case(key + "_number", setk(key, 5))
    data_case(key + "_null", setk(key, None))
data_case("note_list", setk("note_ru", ["a"]))
data_case("note_empty", setk("note_ru", ""))
data_case("note_multiline", setk("note_ru", "a\nb\r\nc\u2028d\u000ce"))
data_case("note_unicode", setk("note_ru", "ёж \U0001f642 \"q\" " + B + " \t\u0001"))
data_case("note_nul", setk("note_ru", "a\u0000b"))
data_case("note_marker", setk("note_ru", BEGIN.decode()))
data_case("id_empty", setk("id", ""))
data_case("id_unicode", setk("id", "ёж 'q'"))
data_case("id_quote", setk("id", "a\"b"))
data_case("id_tab", setk("id", "a\tb"))
data_case("id_slash", setk("id", "a/b"))
data_case("id_nul", setk("id", "a\u0000b"))
data_case("id_backslash", setk("id", "a" + B + "b"))


def moved(source, where):
    def fn(v, d):
        old = d / EX / first(v)["source"]
        new = d / EX / where
        new.parent.mkdir(parents=True, exist_ok=True)
        if new.resolve() != old.resolve():
            shutil.copy2(old, new)
        first(v)["source"] = source
    return fn


NAME0 = "x_source.lm3"
for key, source, where in [("dot", "./" + NAME0, NAME0), ("sub", "sub/" + NAME0, "sub/" + NAME0),
                           ("sub_backslash", "sub" + B + NAME0, "sub/" + NAME0), ("double_slash", "sub//" + NAME0, "sub/" + NAME0),
                           ("inner_dot", "sub/./" + NAME0, "sub/" + NAME0), ("dotdot", "sub/../" + NAME0, NAME0),
                           ("parent", "../operator_depth/" + NAME0, NAME0), ("cyrillic", "под/ёж.lm3", "под/ёж.lm3"),
                           ("quote", "a'b.lm3", "a'b.lm3"), ("space", "a b.lm3", "a b.lm3"), ("trailing_slash", NAME0 + "/", NAME0),
                           ("upper", "X_SOURCE.LM3", NAME0)]:
    data_case("source_" + key, moved(source, where))
data_case("source_empty", setk("source", ""))
data_case("source_dir", setk("source", "."))
data_case("source_nul", setk("source", "README.md\u0000.lm3"))
data_case("source_outside_absolute", setk("source", "C:/Windows/win.ini"))
for key in ("sha256", "markdown", "block", "line", "source_markdown_sync"):
    data_case("case_has_" + key, setk(key, "old"))
data_case("case_has_all", lambda v, d: first(v).update({"line": 1, "sha256": 2, "zz": 3, "block": 4}))


def reorder(v, d):
    c = first(v)
    v["positive"][0] = {k: c[k] for k in reversed(list(c))}


data_case("case_reordered", reorder)
data_case("case_extra_values", setk("expected", {"empty": [], "obj": {}, "n": [0, -1, 123456789012345678901234567890],
                                                  "f": [1.5, -0.0, 1e300, 1e-7, 100.0, 3.14159], "s": "a/b"}))
text_case("raw_float_forms", '"expected":', '"zz": [1.50, 1E3, 1e+05, 0.0001, 1e16, 12345678901234567.0, -0, 1e400, NaN, Infinity, -Infinity], "expected":')
text_case("raw_escapes_value", '"expected":', '"zz": "' + B + 'u0416' + B + '/' + B + 'u0041' + B + 'ud83d' + B + 'ude42' + B + 'u001f", "expected":')
text_case("raw_escapes_key", '"expected":', '"' + B + 'u0416' + B + '/k": 1, "expected":')
text_case("raw_escaped_id_key", '"id":', '"' + B + 'u0069d":')
text_case("raw_escaped_source_key", '"source":', '"s' + B + 'u006furce":')
text_case("raw_dup_key", '"expected":', '"zz": 1, "zz": 2, "expected":')
text_case("raw_dup_id", '"expected":', '"id": "other_id", "expected":')
text_case("raw_dup_positive", '"positive":', '"positive": [], "positive":')
text_case("raw_negative_escapes", '"negative":', '"negative": ["' + B + 'u0416", 1.50, "' + B + '/"], "unused":')
text_case("raw_lone_surrogate_note", '"note_ru": "', '"note_ru": "' + B + 'ud800')
text_case("raw_lone_surrogate_extra", '"expected":', '"zz": "' + B + 'udc00", "expected":')
case("readme_no_marker", edit(README, lambda b: b.split(BEGIN)[0]))
case("readme_missing", drop(README))
case("readme_bad_utf8", edit(README, lambda b: b + b"\xff"))
case("readme_tail_unicode_ws", edit(README, lambda b: b.split(BEGIN)[0] + "\u3000\x1c".encode() + b"\n" + BEGIN))
case("readme_sep", edit(README, lambda b: "a\x0cb\u2028c\n".encode() + b))
case("source_sep_crlf", lambda d: [p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n") + "\x85".encode())
                                   for p in sorted((d / EX).glob("*.lm3"))])
case("source_bad_utf8", lambda d: sorted((d / EX).glob("*.lm3"))[0].write_bytes(b"\xff"))
case("source_nul_byte", lambda d: sorted((d / EX).glob("*.lm3"))[0].write_bytes(b"a\x00b\n"))
case("output_bad_utf8_partial", both(edit(CAT / "index.tsv", lambda b: b + b"x"), edit(CAT / "places.tsv", lambda b: b + b"\xff"),
                                     edit(VAL, lambda b: b + b"x")), [], ["--check"])
case("output_is_dir", to_dir(CAT / "places.tsv"))
case("extra_source_ignored", put(EX / "999_extra.lm3", b"x\n"))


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


case("locked_cases", lambda d: None, ["--check"], [], hold=lock(CASES_JSON))
case("locked_output", edit(CAT / "index.tsv", lambda b: b + b"x"), ["--check"], [], hold=lock(CAT / "index.tsv"))
for i, args in enumerate([["-h"], ["--help"], ["--h"], ["--c"], ["--check"], ["--checkq"], ["--check=1"], ["-hx"],
                          ["-hh=1"], ["-h-"], ["-c"], ["-5"], ["x"], ["--"], ["--", "--check"], ["--=x"],
                          ["--bogus", "-h"], ["--check", "x"], ["- h"], ["--c="], [""]]):
    case("args_%02d %s" % (i, " ".join(args).replace("=", "_eq_")), edit(CAT / "index.tsv", lambda b: b + b"x\n"), args)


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
        print("      old:", (o[1] or o[3].strip().split(b"\n")[-1])[:170])
        print("      new:", (n[1] or n[3].strip().split(b"\n")[-1])[:170])
        if files:
            print("      files:", [f.rsplit("/", 1)[-1] for f in files][:5])
print("cases", count, "different", len(bad))
print(bad)
