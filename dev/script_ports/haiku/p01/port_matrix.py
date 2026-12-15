"""Matrix comparison: the old Python check_coverage.py against the L2 port, on identical copies of the pinned tree.

Run only through: lmx-dev --root <LMX> sandbox-build --cwd <p01> -- <python> -I <this file>
Writes matrix/ and receipts/ under this folder. Reads the pinned reference tree in ref/ and the port in app/.
"""
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

P01 = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p01")
REF = P01 / "ref"
EXE = P01 / "app" / "check_coverage.exe"
VAL = "docs/com.mtk.map/validation"
MATRIX = P01 / "matrix"
RECEIPTS = P01 / "receipts"
PY = sys.executable
INPUTS = ("coverage_storage.json", "coverage_tags.json", "java_method_inventory.json")
ASSERTS = ("duplicate mapping", "duplicate inventory item", "overlapping ownership", "{'missing'")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path, data, crlf=False):
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if crlf:
        text = text.replace("\n", "\r\n")
    path.write_bytes(text.encode("utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rm_tree(path):
    def fix(func, target, _exc):
        os.chmod(target, stat.S_IWRITE)
        func(target)
    if path.exists():
        shutil.rmtree(path, onerror=fix)


def run_python(cwd):
    return [PY, "-X", "utf8", "-B", VAL + "/check_coverage.py"], None


def run_port(cwd):
    shutil.copy2(EXE, cwd / VAL / "check_coverage.exe")
    return [str(cwd / VAL / "check_coverage.exe")], None


def execute(argv, cwd, env=None):
    result = subprocess.run(argv, cwd=cwd, capture_output=True, timeout=120, env=env)
    lines = result.stderr.splitlines(keepends=True)
    last = lines[-1] if lines else b""
    return {"exit": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
            "last_hex": last.hex(), "last": last.decode("utf-8", "replace")}


def make(name, mutate, crlf=False, readonly=False):
    """Create matrix/<name>/{old,new}, apply mutate to the old copy, and give the same inputs to new."""
    root = MATRIX / name
    rm_tree(root)
    for side in ("old", "new"):
        shutil.copytree(REF, root / side)
    old_val = root / "old" / VAL
    if mutate is not None:
        mutate(old_val)
    for input_name in INPUTS:
        source = old_val / input_name
        target = root / "new" / VAL / input_name
        if source.exists():
            shutil.copy2(source, target)
        elif target.exists():
            target.unlink()
    if crlf:
        for side in ("old", "new"):
            for input_name in INPUTS:
                path = root / side / VAL / input_name
                if path.exists():
                    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    if readonly:
        for side in ("old", "new"):
            os.chmod(root / side / VAL / "coverage_summary.json", stat.S_IREAD)
    return root


def compare(name, root, expect_fail, runner_old=run_python, runner_new=run_port, env_new=None, cwd_override=None):
    results = {}
    for side, runner in (("old", runner_old), ("new", runner_new)):
        cwd = cwd_override[side] if cwd_override else root / side
        summary = root / side / VAL / "coverage_summary.json"
        before = sha(summary) if summary.exists() else None
        argv, env = runner(cwd)
        if side == "new" and env_new is not None:
            env = env_new(cwd)
        outcome = execute(argv, cwd, env)
        outcome["summary_before"] = before
        outcome["summary_after"] = sha(summary) if summary.exists() else None
        outcome["summary_unchanged"] = before == outcome["summary_after"]
        outcome["summary_bytes"] = summary.read_bytes() if summary.exists() else b""
        results[side] = outcome
    old, new = results["old"], results["new"]
    checks = {
        "exit_equal": old["exit"] == new["exit"],
        "stdout_equal": old["stdout"] == new["stdout"],
    }
    if expect_fail:
        checks["exit_is_1"] = new["exit"] == 1
        checks["summary_unchanged_both"] = old["summary_unchanged"] and new["summary_unchanged"]
        if any(text in old["last"] for text in ASSERTS):
            checks["last_line_equal"] = old["last_hex"] == new["last_hex"]
    else:
        checks["summary_bytes_equal"] = old["summary_bytes"] == new["summary_bytes"]
    logs = root / "logs"
    logs.mkdir(exist_ok=True)
    for side in ("old", "new"):
        (logs / (side + ".stdout")).write_bytes(results[side]["stdout"])
        (logs / (side + ".stderr")).write_bytes(results[side]["stderr"])
        (logs / (side + ".summary.json")).write_bytes(results[side]["summary_bytes"])
    record = {"case": name, "expect_fail": expect_fail, "checks": checks, "pass": all(checks.values())}
    for side in ("old", "new"):
        record[side] = {k: v for k, v in results[side].items() if k not in ("stdout", "stderr", "summary_bytes")}
        record[side]["stdout_bytes"] = len(results[side]["stdout"])
        record[side]["stderr_bytes"] = len(results[side]["stderr"])
    return record


# ---- mutations on the old copy (inputs are then given to the new copy) ----

def storage(val):
    return val / "coverage_storage.json"


def tags(val):
    return val / "coverage_tags.json"


def inventory(val):
    return val / "java_method_inventory.json"


def m_dupmap(val):
    d = load(storage(val))
    d["entries"].append(d["entries"][0])
    dump(storage(val), d)


def m_dupinv(val):
    d = load(inventory(val))
    d["declarations"].append(d["declarations"][0])
    dump(inventory(val), d)


def m_overlap(val):
    s = load(storage(val))["entries"][0]
    d = load(tags(val))
    d["methods"].append({"class": s["class"], "name": s["method"], "line": s["line"],
                         "original_archive_path": "include_languages/" + s["source"], "status": s["status"]})
    dump(tags(val), d)


def m_missing(val):
    d = load(storage(val))
    del d["entries"][5]
    dump(storage(val), d)


def m_extra(val):
    d = load(tags(val))
    d["methods"].append({"class": "Nope", "name": "absent", "line": 1,
                         "original_archive_path": "include_languages/com.mtk.map/com/mtk/map/Nope.java",
                         "status": "SOURCE_TODO"})
    dump(tags(val), d)


def m_allgone(val):
    d = load(storage(val))
    d["entries"] = []
    dump(storage(val), d)


def m_reverse(val):
    d = load(storage(val))
    d["entries"].reverse()
    dump(storage(val), d)


def m_shift(val):
    d = load(storage(val))
    for row in d["entries"]:
        row["line"] = row["line"] + 1
    dump(storage(val), d)


def m_quote(val):
    d = load(storage(val))
    d["entries"][0]["status"] = 'A "quoted" status'
    dump(storage(val), d)


def m_backslash(val):
    d = load(storage(val))
    d["entries"][0]["status"] = "back\\slash"
    dump(storage(val), d)


def m_apostrophe(val):
    # the method and its inventory declaration are renamed together: no mismatch, exit 0 expected
    d = load(storage(val))
    row = d["entries"][0]
    old_name = row["method"]
    row["method"] = "o'k"
    dump(storage(val), d)
    inv = load(inventory(val))
    for decl in inv["declarations"]:
        if decl["class"] == row["class"] and decl["name"] == old_name and decl["line"] == row["line"]:
            decl["name"] = "o'k"
    dump(inventory(val), inv)


def m_apostrophe_missing(val):
    # only the storage method is renamed: the port and Python must print the key with repr quotes
    d = load(storage(val))
    d["entries"][0]["method"] = "o'k"
    dump(storage(val), d)


def m_repr_chars(val):
    d = load(storage(val))
    d["entries"][0]["method"] = "a\tb\\c'd\"e\u0001\u007f"
    dump(storage(val), d)


def m_nonascii(val):
    d = load(storage(val))
    d["entries"][0]["status"] = "статус"
    dump(storage(val), d)


def m_empty_all(val):
    for path, key in ((storage(val), "entries"), (tags(val), "methods"), (inventory(val), "declarations")):
        d = load(path)
        d[key] = []
        dump(path, d)


def m_badjson(val):
    tags(val).write_bytes(tags(val).read_bytes() + b"x")


def m_noinput(val):
    tags(val).unlink()


def m_nostatus_dup(val):
    d = load(storage(val))
    del d["entries"][0]["status"]
    d["entries"].append(d["entries"][1])
    dump(storage(val), d)


def main():
    MATRIX.mkdir(exist_ok=True)
    RECEIPTS.mkdir(exist_ok=True)
    results = []
    results.append(compare("success", make("success", None), False))
    cases = [
        ("dupmap", m_dupmap, {}),
        ("dupinv", m_dupinv, {}),
        ("overlap", m_overlap, {}),
        ("missing", m_missing, {}),
        ("extra", m_extra, {}),
        ("allgone", m_allgone, {}),
        ("reverse", m_reverse, {}),
        ("shift", m_shift, {}),
        ("quote", m_quote, {}),
        ("backslash", m_backslash, {}),
        ("apostrophe_missing", m_apostrophe_missing, {}),
        ("repr_chars", m_repr_chars, {}),
        ("nonascii", m_nonascii, {}),
        ("nostatus_dup", m_nostatus_dup, {}),
        ("empty_all", m_empty_all, {}),
        ("badjson", m_badjson, {}),
        ("noinput", m_noinput, {}),
    ]
    for name, mutate, options in cases:
        expect_fail = name not in ("reverse", "quote", "backslash", "nonascii", "empty_all")
        results.append(compare(name, make(name, mutate, **options), expect_fail))
    results.append(compare("apostrophe", make("apostrophe", m_apostrophe), False))
    results.append(compare("crlf", make("crlf", None, crlf=True), False))
    results.append(compare("readonly", make("readonly", None, readonly=True), True))

    # run by name from another directory: the port by its name on PATH, the old script by its absolute path
    root = make("byname", None)
    elsewhere = root / "elsewhere"
    elsewhere.mkdir()
    exe_dir = root / "new" / VAL

    def byname_new(cwd):
        return ["cmd", "/c", "check_coverage.exe"], None

    def byname_env(cwd):
        env = dict(os.environ)
        env["PATH"] = str(exe_dir) + os.pathsep + env.get("PATH", "")
        return env

    def byname_old(cwd):
        return [PY, "-X", "utf8", "-B", str(root / "old" / VAL / "check_coverage.py")], None

    shutil.copy2(EXE, exe_dir / "check_coverage.exe")
    results.append(compare("byname", root, False,
                           runner_old=byname_old, runner_new=byname_new, env_new=byname_env,
                           cwd_override={"old": elsewhere, "new": elsewhere}))

    out = RECEIPTS / "matrix-results.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    failed = [r["case"] for r in results if not r["pass"]]
    for r in results:
        print(r["case"], "PASS" if r["pass"] else "FAIL", "old exit", r["old"]["exit"], "new exit", r["new"]["exit"],
              "last:", r["new"]["last"].strip()[:100], flush=True)
    print("cases", len(results), "failed", failed, flush=True)
    print("results:", out, flush=True)
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
