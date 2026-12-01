"""Comparison of the Python host oracle with the L2 port on copied trees.

Usage (inside the application sandbox): python -I -B p0_matrix.py <case dir> <port exe> <reference tree>
Each case runs twice: the Python script on a copy of the tree (old side) and the port on another copy (new side).
Exit codes, stdout, the report bytes (generated_utc masked) and the first stderr line are compared.
"""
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
REF = Path(sys.argv[3]).resolve()
assert M.is_dir() and EXE.is_file() and REF.is_dir()
PKG = Path("docs/com.mtk.map")
VAL = PKG / "validation"
SCRIPT = VAL / "p0_host_oracle.py"
REPORT = VAL / "p0_host_report.json"
EXP = Path("tests/parser/current/expectations.json")
STAMP = re.compile(rb'"generated_utc": "[^"]*"')
RUNTIME = re.compile(rb'"runtime": "[^"]*"')
PY_RUNTIME = b'"runtime": "Python host arithmetic and inspection of supplied fixtures only"'
LMX_RUNTIME = b'"runtime": "LMX host arithmetic and inspection of supplied fixtures only"'
SIX = [
    ("string_mark_empty.lmx", 2),
    ("string_mark_character_number.lmx", 7),
    ("string_mark_non_bmp_character.lmx", 2),
    ("string_mark_c_prefix.lmx", 4),
    ("string_mark_triple.lmx", 4),
    ("string_mark_backslash_brace.lmx", 3),
]
SIX_NAMES = {n for n, _ in SIX}


def write(tree, rel, data):
    p = tree / rel
    assert str(p) and p.name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def orig(tree):
    return (tree / EXP).read_bytes().decode("utf-8")


def load_list(tree):
    return json.loads(orig(tree))


def dump_list(tree, items):
    write(tree, EXP, json.dumps(items, ensure_ascii=False, indent=2) + "\n")


def entry_index(items, name):
    for i, x in enumerate(items):
        if isinstance(x, dict) and "path" in x and Path(x["path"]).name == name:
            last = i
    return last


def minimal(paths=None, stdouts=None, extra=()):
    """Raw JSON text with exactly the six needed entries, then the extra raw entries.
    paths/stdouts: name -> raw JSON fragment."""
    rows = []
    for name, want in SIX:
        p = (paths or {}).get(name, json.dumps("tests/parser/current/" + name))
        s = (stdouts or {}).get(name, json.dumps("MIX at %d" % want))
        rows.append('{"path": %s, "stdout_exact": %s}' % (p, s))
    rows.extend(extra)
    return "[\n" + ",\n".join(rows) + "\n]\n"


def case_ok(t):
    pass


def case_ctrl_mix_3(t):
    items = load_list(t)
    i = entry_index(items, "string_mark_empty.lmx")
    items[i]["stdout_exact"] = items[i]["stdout_exact"].replace("MIX at 2", "MIX at 3", 1)
    dump_list(t, items)


def case_dup_first_wrong(t):
    items = load_list(t)
    items.insert(0, {"path": "tests/parser/current/string_mark_empty.lmx", "stdout_exact": "MIX at 9"})
    dump_list(t, items)


def case_dup_last_wrong(t):
    items = load_list(t)
    items.append({"path": "tests/parser/current/string_mark_empty.lmx", "stdout_exact": "MIX at 9"})
    dump_list(t, items)


def case_dup_key_in_entry(t):
    items = load_list(t)
    text = json.dumps(items, ensure_ascii=False, indent=2)
    key = '"path": "tests/parser/current/string_mark_empty.lmx"'
    assert text.count(key) >= 1
    text = text.replace(key, '"path": "tests/parser/current/zz_none.lmx", ' + key, 1)
    write(t, EXP, text + "\n")


def case_empty_array(t):
    write(t, EXP, "[]\n")


def case_empty_object(t):
    write(t, EXP, "{}\n")


def case_top_object(t):
    write(t, EXP, '{"a": 1}\n')


def case_array_of_strings(t):
    write(t, EXP, '["tests/parser/current/string_mark_empty.lmx"]\n')


def case_entry_missing_path(t):
    items = load_list(t)
    del items[0]["path"]
    dump_list(t, items)


def case_entry_number_path(t):
    items = load_list(t)
    items[0]["path"] = 5
    dump_list(t, items)


def case_missing_stdout_unrelated(t):
    items = load_list(t)
    i = next(k for k, x in enumerate(items) if Path(x["path"]).name not in SIX_NAMES)
    del items[i]["stdout_exact"]
    dump_list(t, items)


def case_missing_stdout_looked(t):
    items = load_list(t)
    i = entry_index(items, "string_mark_empty.lmx")
    del items[i]["stdout_exact"]
    dump_list(t, items)


def case_number_stdout_unrelated(t):
    items = load_list(t)
    i = next(k for k, x in enumerate(items) if Path(x["path"]).name not in SIX_NAMES)
    items[i]["stdout_exact"] = 7
    dump_list(t, items)


def case_fullwidth_digit(t):
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": json.dumps("MIX at ２")}))


def case_escaped_digit(t):
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": r'"MIX at 2"'}))


def case_surrogate_digit(t):
    # U+1D7D0 (MATHEMATICAL BOLD DIGIT TWO) written as a JSON surrogate pair
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": json.dumps("MIX at \U0001d7d0")}))


def case_empty_entry_object(t):
    write(t, EXP, "[{}]\n")


def case_empty_stdout(t):
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": '""'}))


def case_name_case(t):
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": json.dumps("tests/parser/current/String_Mark_Empty.lmx")}))


def case_no_digit_then_match(t):
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": '"MIX at x MIX at 2"'}))


def case_huge_digits(t):
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": '"MIX at 99999999999999999999"'}))


def case_lone_surrogate(t):
    write(t, EXP, minimal(stdouts={"string_mark_empty.lmx": json.dumps("\ud800 MIX at 2")}))


def case_backslash_path(t):
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": r'"tests\\parser\\current\\string_mark_empty.lmx"'}))


def case_trailing_slash_path(t):
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": '"tests/parser/current/string_mark_empty.lmx/"'}))


def case_dotdot_path(t):
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": '"tests/parser/current/../current/string_mark_empty.lmx"'}))


def case_dot_component(t):
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": '"tests/parser/current/./string_mark_empty.lmx/."'}))


def case_apostrophe_dir(t):
    (t / "tests/parser/current/x'y").mkdir(parents=True, exist_ok=True)
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": json.dumps("tests/parser/current/x'y/../string_mark_empty.lmx")}))


def case_cyrillic_dir(t):
    (t / "tests/parser/current/тест").mkdir(parents=True, exist_ok=True)
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": json.dumps("tests/parser/current/тест/../string_mark_empty.lmx")}))


def case_absolute_path(t):
    absolute = (REF / "tests/parser/current/string_mark_empty.lmx").as_posix()
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": json.dumps(absolute)}))


def case_nul_path(t):
    write(t, EXP, minimal(paths={"string_mark_empty.lmx": r'"tests/parser/current/string_mark_empty.lmx\u0000"'}))


def case_dup_nul_dir(t):
    # a later entry whose NUL sits in a directory name: the script takes it (last wins) and cannot open it
    write(t, EXP, minimal(extra=['{"path": "tests/parser/current/x\\u0000/string_mark_empty.lmx", "stdout_exact": "MIX at 2"}']))


def case_dup_nul_in_name(t):
    # a later entry whose last component holds the NUL: its name matches no fixture, so the first entry is used
    write(t, EXP, minimal(extra=['{"path": "tests/parser/current/string_mark_empty.lmx\\u0000", "stdout_exact": "MIX at 9"}']))


def case_empty_fixture(t):
    write(t, "tests/parser/current/string_mark_empty.lmx", b"")


def case_bom_fixture(t):
    data = (t / "tests/parser/current/string_mark_empty.lmx").read_bytes()
    write(t, "tests/parser/current/string_mark_empty.lmx", b"\xef\xbb\xbf" + data)


def case_invalid_fixture(t):
    data = (t / "tests/parser/current/string_mark_empty.lmx").read_bytes()
    write(t, "tests/parser/current/string_mark_empty.lmx", data + b"\xff")


def case_crlf_fixture(t):
    data = (t / "tests/parser/current/string_mark_empty.lmx").read_bytes()
    write(t, "tests/parser/current/string_mark_empty.lmx", data.replace(b"\n", b"\r\n") + b"\r\n")


def case_fixture_token_changed(t):
    data = (t / "tests/parser/current/string_mark_empty.lmx").read_bytes()
    assert b"a{}b" in data
    write(t, "tests/parser/current/string_mark_empty.lmx", data.replace(b"a{}b", b"a{}c"))


def case_expectations_bom(t):
    write(t, EXP, b"\xef\xbb\xbf" + (t / EXP).read_bytes())


def case_expectations_invalid_utf8(t):
    write(t, EXP, b"[\xff" + (t / EXP).read_bytes()[1:])


def case_expectations_trailing(t):
    write(t, EXP, (t / EXP).read_bytes() + b"x")


def case_report_readonly(t):
    rp = t / REPORT
    assert rp.exists()
    os.chmod(rp, stat.S_IREAD)


CASES = [
    ("ok", case_ok, "run"),
    ("ctrl_mix_3", case_ctrl_mix_3, "run"),
    ("dup_first_wrong", case_dup_first_wrong, "run"),
    ("dup_last_wrong", case_dup_last_wrong, "run"),
    ("dup_key_in_entry", case_dup_key_in_entry, "run"),
    ("empty_array", case_empty_array, "run"),
    ("empty_object", case_empty_object, "run"),
    ("top_object", case_top_object, "run"),
    ("array_of_strings", case_array_of_strings, "run"),
    ("entry_missing_path", case_entry_missing_path, "run"),
    ("entry_number_path", case_entry_number_path, "run"),
    ("missing_stdout_unrelated", case_missing_stdout_unrelated, "run"),
    ("missing_stdout_looked", case_missing_stdout_looked, "run"),
    ("number_stdout_unrelated", case_number_stdout_unrelated, "run"),
    ("fullwidth_digit", case_fullwidth_digit, "run"),
    ("escaped_digit", case_escaped_digit, "run"),
    ("surrogate_digit", case_surrogate_digit, "run"),
    ("no_digit_then_match", case_no_digit_then_match, "run"),
    ("huge_digits", case_huge_digits, "run"),
    ("lone_surrogate", case_lone_surrogate, "run"),
    ("backslash_path", case_backslash_path, "run"),
    ("trailing_slash_path", case_trailing_slash_path, "run"),
    ("dotdot_path", case_dotdot_path, "run"),
    ("dot_component", case_dot_component, "run"),
    ("apostrophe_dir", case_apostrophe_dir, "run"),
    ("cyrillic_dir", case_cyrillic_dir, "run"),
    ("absolute_path", case_absolute_path, "run"),
    ("nul_path", case_nul_path, "run"),
    ("dup_nul_dir", case_dup_nul_dir, "run"),
    ("dup_nul_in_name", case_dup_nul_in_name, "run"),
    ("empty_fixture", case_empty_fixture, "run"),
    ("bom_fixture", case_bom_fixture, "run"),
    ("invalid_fixture", case_invalid_fixture, "run"),
    ("crlf_fixture", case_crlf_fixture, "run"),
    ("fixture_token_changed", case_fixture_token_changed, "run"),
    ("expectations_bom", case_expectations_bom, "run"),
    ("expectations_invalid_utf8", case_expectations_invalid_utf8, "run"),
    ("expectations_trailing", case_expectations_trailing, "run"),
    ("report_readonly", case_report_readonly, "run"),
    ("empty_entry_object", case_empty_entry_object, "run"),
    ("empty_stdout", case_empty_stdout, "run"),
    ("name_case", case_name_case, "run"),
    ("run_by_name_other_dir", case_ok, "byname"),
]


def clear(func, path, _exc):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def fresh_tree(side_dir):
    if side_dir.exists():
        shutil.rmtree(side_dir, onexc=clear)
    shutil.copytree(REF, side_dir, ignore=shutil.ignore_patterns("py-report.json", "ref-*.txt", "port-*.txt"))


def report_bytes(tree):
    rp = tree / REPORT
    if not rp.exists():
        return b"<absent>"
    # generated_utc is masked; the runtime value is masked too and checked per side (LMX port vs Python script)
    return RUNTIME.sub(b'"runtime": "R"', STAMP.sub(b'"generated_utc": "T"', rp.read_bytes()))


def runtime_of(tree):
    rp = tree / REPORT
    if not rp.exists():
        return b"<absent>"
    m = RUNTIME.search(rp.read_bytes())
    return m.group(0) if m else b"<none>"


def run_old(tree, byname):
    script = (tree / SCRIPT).resolve().as_posix()
    if byname:
        other = tree / "elsewhere"
        other.mkdir(exist_ok=True)
        return subprocess.run([sys.executable, "-X", "utf8", "-B", script], cwd=other,
                              capture_output=True, timeout=600)
    return subprocess.run([sys.executable, "-X", "utf8", "-B", SCRIPT.as_posix()], cwd=tree,
                          capture_output=True, timeout=600)


def run_new(tree, byname):
    exe = tree / VAL / "p0_host_oracle.exe"
    if byname:
        other = tree / "elsewhere"
        other.mkdir(exist_ok=True)
        env = dict(os.environ)
        env["PATH"] = str((tree / VAL).resolve()) + os.pathsep + env.get("PATH", "")
        return subprocess.run(["cmd", "/c", "p0_host_oracle.exe"], cwd=other, env=env,
                              capture_output=True, timeout=600)
    return subprocess.run([exe.as_posix()], cwd=tree, capture_output=True, timeout=600)


results = []
bad = []
for name, setup, mode in CASES:
    res = {}
    for side in ("old", "new"):
        tree = M / name / side
        fresh_tree(tree)
        setup(tree)
        if side == "new":
            shutil.copy2(EXE, tree / VAL / "p0_host_oracle.exe")
            r = run_new(tree, mode == "byname")
        else:
            r = run_old(tree, mode == "byname")
        rep = report_bytes(tree)
        err = r.stderr.decode("utf-8", "replace").strip().split("\n")
        rt = runtime_of(tree)
        wanted = PY_RUNTIME if side == "old" else LMX_RUNTIME
        res[side] = {"rc": r.returncode, "stdout": r.stdout, "report": rep,
                     "stderr_last": err[-1][:160] if err and err[0] else "",
                     "runtime_ok": (rt == wanted) if r.returncode == 0 else None, "runtime": rt}
        (M / name / (side + ".stdout")).write_bytes(r.stdout)
        (M / name / (side + ".stderr")).write_bytes(r.stderr)
    o, n = res["old"], res["new"]
    diffs = [w for w, same in (("rc", o["rc"] == n["rc"]), ("stdout", o["stdout"] == n["stdout"]),
                               ("report", o["report"] == n["report"])) if not same]
    if o["runtime_ok"] is False or n["runtime_ok"] is False:
        diffs.append("runtime")
        print("      runtime old:", o["runtime"], "new:", n["runtime"])
    verdict = "SAME" if not diffs else "DIFF " + " ".join(diffs)
    print(f"{name:26} rc {o['rc']}|{n['rc']} out {len(o['stdout']):>4}|{len(n['stdout']):<4} "
          f"report {'same' if o['report'] == n['report'] else 'differs'} {verdict}")
    if diffs:
        bad.append(name)
        print("      old stderr:", o["stderr_last"])
        print("      new stderr:", n["stderr_last"])
    results.append({"case": name, "mode": mode, "rc_old": o["rc"], "rc_new": n["rc"],
                    "stdout_same": o["stdout"] == n["stdout"], "report_same": o["report"] == n["report"],
                    "stderr_old": o["stderr_last"], "stderr_new": n["stderr_last"], "verdict": verdict})

out = M / "p0-matrix-results.json"
out.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("cases", len(CASES), "different", len(bad), bad)
