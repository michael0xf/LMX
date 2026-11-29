"""Matrix comparison: the Python static_check.py against the L2 port, on identical copies of the reference tree.

Run only through: lmx-dev --root <LMX> sandbox-build --cwd <p02> -- <python> -I <this file>
Writes matrix/ and receipts/ under this folder. Reads the reference copy in ref/ and the port in app/.
"""
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

P02 = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p02")
REF = P02 / "ref"
EXE = P02 / "app" / "static_check.exe"
DOCS = "docs/com.mtk.map"
VAL = DOCS + "/validation"
MATRIX = P02 / "matrix"
RECEIPTS = P02 / "receipts"
PY = sys.executable
ROOT_LOGS = {"ref-stdout.txt", "ref-stderr.txt", "port-stdout.txt", "port-stderr.txt", "py-report.json"}


def ignore_root_extras(directory, names):
    # the reference copy keeps this harness's own outputs at its top level; java_original files are kept
    ignored = set()
    if Path(directory).resolve() == REF.resolve():
        ignored |= ROOT_LOGS & set(names)
    ignored |= {n for n in names if n == "static_check.exe"}
    return ignored


IGNORE = ignore_root_extras
TIME_RE = re.compile(rb'"generated_utc": "[^"]*"')


def rm_tree(path):
    def fix(func, target, _exc):
        os.chmod(target, stat.S_IWRITE)
        func(target)
    if path.exists():
        shutil.rmtree(path, onerror=fix)


def read_text(path):
    return path.read_text(encoding="utf-8")


def base_of(side_root):
    return side_root / DOCS


def first_root(root):
    for folder in ("src", "p0", "examples"):
        for path in sorted((base_of(root) / folder).glob("*.lmx")):
            m = re.search(r"^(Map\w*)\s*:(?::|$)", read_text(path), re.M)
            if m:
                return m.group(1)
    raise SystemExit("no root found")


def first_child(root, owner):
    # the first child field of owner, to use a real path step in the good case
    for folder in ("src", "p0", "examples"):
        for path in sorted((base_of(root) / folder).glob("*.lmx")):
            text = read_text(path)
            m = re.search(r"^" + re.escape(owner) + r"\s*:(?::|$)(?:.*\n)*?    (?:[^\s:]+:\s+)?([A-Za-z_]\w*)", text, re.M)
            if m:
                return m.group(1)
    return None


def append(path, text):
    with open(path, "a", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def sources(base):
    out = []
    for folder in ("examples", "p0", "src"):
        out += sorted((base / folder).glob("*.lmx"))
    return out


# ---- mutations, applied to the same relative inputs of both sides ----

def m_none(root):
    pass


def m_unfinished(root):
    append(base_of(root) / "src/anchors.lmx", '\nx "abc\n')


def m_tab(root):
    p = base_of(root) / "src/api.lmx"
    text = read_text(p)
    p.write_text("\t" + text, encoding="utf-8", newline="\n")


def m_blank_nested(root):
    append(base_of(root) / "p0/models.lmx", "\n\n    foo\n")


def m_indent2(root):
    append(base_of(root) / "src/api.lmx", "\n  x\n")


def m_dedent(root):
    append(base_of(root) / "src/bytes.lmx", "\nZ:\n        deep\nshallow\n")


def m_unmatched(root):
    append(base_of(root) / "src/api.lmx", "\n)\n")


def m_unfinished_delim(root):
    append(base_of(root) / "src/api.lmx", "\n(\n")


def m_sync(root):
    append(base_of(root) / "src/api.lmx", "\nsynchronized(x)\n")


def m_dup_root(root):
    owner = first_root(root)
    append(base_of(root) / "examples/tag_cases.lmx", "\n" + owner + ":\n")


def m_dup_mapnil(root):
    append(base_of(root) / "examples/tag_cases.lmx", "\nconst: @: MapNil\n")
    append(base_of(root) / "examples/message_case.lmx", "\nconst: @: MapNil\n")


def m_undefined(root):
    append(base_of(root) / "examples/tag_cases.lmx", "\nx: MapNoSuchName\n")


def m_path_step(root):
    owner = first_root(root)
    append(base_of(root) / "examples/tag_cases.lmx", "\nq " + owner + "\\zz_missing\n")


def m_good_path_step(root):
    owner = first_root(root)
    child = first_child(root, owner)
    if child:
        append(base_of(root) / "examples/tag_cases.lmx", "\nq " + owner + "\\" + child + "\n")


def m_link_missing(root):
    append(base_of(root) / "README.md", "\n[gone](no_such_file.md)\n")


def m_link_mixed(root):
    append(base_of(root) / "README.md",
           "\n[a](https://example.com) [b](#sec) [c](?q) [d](README%2Emd) [e](it's.md) [f](a\"b.md) [g](x\\y.md)\n")


def m_storage_missing(root):
    # the refusal named in the migration instruction for item 2
    p = base_of(root) / "PORT_COVERAGE_STORAGE.md"
    text = read_text(p)
    assert "examples/storage_cases.lmx" in text
    p.write_text(text.replace("examples/storage_cases.lmx", "examples/missing.lmx"), encoding="utf-8", newline="\n")


def m_java_changed(root):
    rows = json.loads(read_text(base_of(root) / "validation/java_original_manifest.json"))["files"]
    p = base_of(root) / "java_original" / rows[0]["path"]
    append(p, "\n// changed\n")


def m_java_extra(root):
    p = base_of(root) / "java_original/extra_file_for_matrix.java"
    p.write_text("class X {}\n", encoding="utf-8", newline="\n")


def m_no_manifest(root):
    (base_of(root) / "validation/java_original_manifest.json").unlink()


def m_manifest_empty(root):
    p = base_of(root) / "validation/java_original_manifest.json"
    p.write_text(json.dumps({"files": []}, indent=2) + "\n", encoding="utf-8", newline="\n")


def m_no_sources(root):
    for path in sources(base_of(root)):
        path.unlink()


def m_crlf(root):
    p = base_of(root) / "src/api.lmx"
    p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))


def m_empty_file(root):
    (base_of(root) / "src/zz_empty.lmx").write_bytes(b"")


def m_report_readonly(root):
    os.chmod(base_of(root) / "validation/static_report.json", stat.S_IREAD)


CASES = [
    ("ok", m_none, 0),
    ("storage_missing", m_storage_missing, 1),
    ("unfinished", m_unfinished, 1),
    ("tab", m_tab, 1),
    ("blank_nested", m_blank_nested, 1),
    ("indent2", m_indent2, 1),
    ("dedent", m_dedent, 1),
    ("unmatched", m_unmatched, 1),
    ("unfinished_delim", m_unfinished_delim, 1),
    ("sync", m_sync, 1),
    ("dup_root", m_dup_root, 1),
    ("dup_mapnil", m_dup_mapnil, 1),
    ("undefined", m_undefined, 1),
    ("path_step", m_path_step, 1),
    ("path_step_child", m_good_path_step, 1),
    ("link_missing", m_link_missing, 1),
    ("link_mixed", m_link_mixed, 1),
    ("java_changed", m_java_changed, 1),
    ("java_extra", m_java_extra, 1),
    ("no_manifest", m_no_manifest, 1),
    ("manifest_empty", m_manifest_empty, 1),
    ("no_sources", m_no_sources, 1),
    ("crlf", m_crlf, 0),
    ("empty_file", m_empty_file, 0),
    ("report_readonly", m_report_readonly, 1),
]


def make(name, mutate):
    root = MATRIX / name
    rm_tree(root)
    for side in ("old", "new"):
        shutil.copytree(REF, root / side, ignore=IGNORE)
        mutate(root / side)
    return root


def execute(argv, cwd, env=None):
    result = subprocess.run(argv, cwd=cwd, capture_output=True, timeout=300, env=env)
    lines = result.stderr.splitlines(keepends=True)
    last = lines[-1] if lines else b""
    return {"exit": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
            "last": last.decode("utf-8", "replace")}


def report_bytes(root_side):
    path = base_of(root_side) / "validation/static_report.json"
    if not path.exists():
        return b""
    return TIME_RE.sub(b'"generated_utc": "T"', path.read_bytes())


def run_pair(name, root, expect_exit, by_name=False):
    results = {}
    for side in ("old", "new"):
        side_root = root / side
        run_cwd = (root / "elsewhere") if by_name else side_root
        if side == "new":
            shutil.copy2(EXE, base_of(side_root) / "validation/static_check.exe")
        if side == "old":
            argv, env = [PY, "-X", "utf8", "-B", VAL + "/static_check.py"], None
            if by_name:
                argv = [PY, "-X", "utf8", "-B", str(base_of(side_root) / "validation/static_check.py")]
            results[side] = execute(argv, run_cwd, env)
        else:
            if by_name:
                env = dict(os.environ)
                env["PATH"] = str(base_of(side_root) / "validation") + os.pathsep + env.get("PATH", "")
                results[side] = execute(["cmd", "/c", "static_check.exe"], run_cwd, env)
            else:
                results[side] = execute([str(base_of(side_root) / "validation/static_check.exe")], run_cwd)
        results[side]["report"] = report_bytes(side_root)
    old, new = results["old"], results["new"]
    checks = {
        "exit_equal": old["exit"] == new["exit"],
        "exit_expected": new["exit"] == expect_exit,
        "stdout_equal": old["stdout"] == new["stdout"],
        "report_equal": old["report"] == new["report"],
    }
    if old["stdout"] == b"" and old["exit"] == 1:
        checks["stdout_empty_on_refusal"] = new["stdout"] == b""
    record = {"case": name, "pass": all(checks.values()), "checks": checks,
              "old_exit": old["exit"], "new_exit": new["exit"],
              "old_stdout_bytes": len(old["stdout"]), "new_stdout_bytes": len(new["stdout"]),
              "old_report_bytes": len(old["report"]), "new_report_bytes": len(new["report"]),
              "old_stderr_last": old["last"].strip()[:160], "new_stderr_last": new["last"].strip()[:160]}
    logs = root / "logs"
    logs.mkdir(exist_ok=True)
    for side in ("old", "new"):
        (logs / (side + ".stdout")).write_bytes(results[side]["stdout"])
        (logs / (side + ".stderr")).write_bytes(results[side]["stderr"])
        (logs / (side + ".report.json")).write_bytes(results[side]["report"])
    return record


def main():
    MATRIX.mkdir(exist_ok=True)
    RECEIPTS.mkdir(exist_ok=True)
    records = []
    for name, mutate, expect in CASES:
        root = make(name, mutate)
        records.append(run_pair(name, root, expect))
    by_name_root = make("by_name", m_none)
    elsewhere = by_name_root / "elsewhere"
    elsewhere.mkdir()
    records.append(run_pair("by_name", by_name_root, 0, by_name=True))
    out = RECEIPTS / "static-matrix-results.json"
    out.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    failed = [r["case"] for r in records if not r["pass"]]
    for r in records:
        print(r["case"], "PASS" if r["pass"] else "FAIL", "exit", r["old_exit"], r["new_exit"],
              "stdout", r["old_stdout_bytes"], r["new_stdout_bytes"], flush=True)
    print("cases", len(records), "failed", failed, flush=True)
    print("results:", out, flush=True)
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
