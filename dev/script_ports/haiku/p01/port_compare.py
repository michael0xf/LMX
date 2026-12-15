"""Compare the old Python check_coverage.py with the L2 port on identical copies of the pinned tree.

Run only through: lmx-dev --root <LMX> sandbox-build --cwd <p01> -- <python> -I <this file>
Writes cases/, receipts/ and mem.log under this folder. Reads the pinned reference tree in ref/ and the port exe in app/.
"""
import ctypes
import hashlib
import json
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

P01 = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p01")
REF = P01 / "ref"
EXE = P01 / "app" / "check_coverage.exe"
VAL = "docs/com.mtk.map/validation"
CASES = P01 / "cases"
RECEIPTS = P01 / "receipts"
MEM_LOG = P01 / "mem.log"
PY = sys.executable


class MemoryStatus(ctypes.Structure):
    _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong),
                ("total_phys", ctypes.c_ulonglong), ("avail_phys", ctypes.c_ulonglong),
                ("total_pagefile", ctypes.c_ulonglong), ("avail_pagefile", ctypes.c_ulonglong),
                ("total_virtual", ctypes.c_ulonglong), ("avail_virtual", ctypes.c_ulonglong),
                ("avail_extended", ctypes.c_ulonglong)]


def mem(tag):
    status = MemoryStatus()
    status.length = ctypes.sizeof(status)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
    text = "%.2f %s availPhysMB=%d availPageFileMB=%d\n" % (
        time.time(), tag, status.avail_phys // 2 ** 20, status.avail_pagefile // 2 ** 20)
    with open(MEM_LOG, "a", encoding="utf-8") as log:
        log.write(text)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fresh(name):
    dest = CASES / name
    if dest.exists():
        shutil.rmtree(dest)
    for side in ("old", "new"):
        shutil.copytree(REF, dest / side)
    return dest


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def mutate(name, action):
    root = fresh(name)
    storage = root / "old" / VAL / "coverage_storage.json"
    tags = root / "old" / VAL / "coverage_tags.json"
    inventory = root / "old" / VAL / "java_method_inventory.json"
    action(root, storage, tags, inventory)
    for name_ in ("coverage_storage.json", "coverage_tags.json", "java_method_inventory.json"):
        shutil.copy2(root / "old" / VAL / name_, root / "new" / VAL / name_)
    return root


def run(side, root, exe_mode):
    cwd = root / side
    if exe_mode:
        shutil.copy2(EXE, cwd / VAL / "check_coverage.exe")
        argv = [str(cwd / VAL / "check_coverage.exe")]
    else:
        argv = [PY, "-X", "utf8", "-B", VAL + "/check_coverage.py"]
    summary = cwd / VAL / "coverage_summary.json"
    before = sha(summary)
    mem("before " + side + " " + root.name)
    stop = threading.Event()

    def sample():
        while not stop.is_set():
            mem("sample " + side + " " + root.name)
            stop.wait(0.05)

    sampler = threading.Thread(target=sample, daemon=True)
    sampler.start()
    try:
        result = subprocess.run(argv, cwd=cwd, capture_output=True, timeout=60)
    except subprocess.TimeoutExpired as error:
        mem("timeout " + side + " " + root.name)
        raise SystemExit("port timed out: " + str(error))
    finally:
        stop.set()
        sampler.join()
    mem("after " + side + " " + root.name + " exit=" + str(result.returncode))
    after = sha(summary)
    stderr_lines = result.stderr.splitlines(keepends=True)
    last = stderr_lines[-1] if stderr_lines else b""
    return {
        "argv": ("<case>/" + side + "/" + VAL + "/check_coverage.exe") if exe_mode
        else "python -X utf8 -B " + VAL + "/check_coverage.py",
        "exit": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "stdout_bytes": len(result.stdout),
        "stdout_sha256": hashlib.sha256(result.stdout).hexdigest(),
        "stderr_bytes": len(result.stderr),
        "stderr_last_line_hex": last.hex(),
        "stderr_last_line": last.decode("ascii", "replace"),
        "summary_sha_before": before,
        "summary_sha_after": after,
        "summary_unchanged": before == after,
        "summary_bytes": summary.read_bytes(),
    }


def compare(name, root, expect_fail):
    old = run("old", root, False)
    new = run("new", root, True)
    checks = {
        "exit_equal": old["exit"] == new["exit"],
        "stdout_bytes_equal": old["stdout"] == new["stdout"],
        "stderr_last_line_equal": old["stderr_last_line_hex"] == new["stderr_last_line_hex"],
        "summary_bytes_equal": old["summary_bytes"] == new["summary_bytes"],
        "summary_unchanged_on_failure": (not expect_fail) or (old["summary_unchanged"] and new["summary_unchanged"]),
    }
    logs = root / "logs"
    logs.mkdir(exist_ok=True)
    for side, data in (("old", old), ("new", new)):
        (logs / (side + ".stdout")).write_bytes(data["stdout"])
        (logs / (side + ".stderr")).write_bytes(data["stderr"])
        (logs / (side + ".summary.json")).write_bytes(data["summary_bytes"])
    for data in (old, new):
        for key in ("stdout", "stderr", "summary_bytes"):
            data.pop(key)
    return {"case": name, "expect_fail": expect_fail, "old": old, "new": new,
            "checks": checks, "pass": all(checks.values())}


def main():
    mem("main start")
    CASES.mkdir(exist_ok=True)
    RECEIPTS.mkdir(exist_ok=True)
    results = []
    results.append(compare("success", fresh("success"), False))

    def dup_storage(root, storage, tags, inventory):
        data = load(storage)
        data["entries"].append(data["entries"][0])
        dump(storage, data)

    def dup_inventory(root, storage, tags, inventory):
        data = load(inventory)
        data["declarations"].append(data["declarations"][0])
        dump(inventory, data)

    def overlap(root, storage, tags, inventory):
        s = load(storage)["entries"][0]
        data = load(tags)
        data["methods"].append({
            "class": s["class"], "name": s["method"], "line": s["line"],
            "original_archive_path": "include_languages/" + s["source"], "status": s["status"],
        })
        dump(tags, data)

    def missing(root, storage, tags, inventory):
        data = load(storage)
        del data["entries"][5]
        dump(storage, data)

    results.append(compare("dup_storage", mutate("dup_storage", dup_storage), True))
    results.append(compare("dup_inventory", mutate("dup_inventory", dup_inventory), True))
    results.append(compare("overlap", mutate("overlap", overlap), True))
    results.append(compare("missing", mutate("missing", missing), True))

    def extra(root, storage, tags, inventory):
        data = load(tags)
        data["methods"].append({
            "class": "Nope", "name": "absent", "line": 1,
            "original_archive_path": "include_languages/com.mtk.map/com/mtk/map/Nope.java",
            "status": "SOURCE_TODO",
        })
        dump(tags, data)

    results.append(compare("extra", mutate("extra", extra), True))
    out = RECEIPTS / "results.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    for r in results:
        print(r["case"], "PASS" if r["pass"] else "FAIL", r["checks"], flush=True)
        print("   old exit", r["old"]["exit"], "last:", r["old"]["stderr_last_line"].strip(), flush=True)
        print("   new exit", r["new"]["exit"], "last:", r["new"]["stderr_last_line"].strip(), flush=True)
    print("results:", out, flush=True)
    mem("main end")
    return 0 if all(r["pass"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
