"""Build the L2 application and replay the published Python command beside build-runtime."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from threading import Event
import time
import uuid


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = ROOT / "docs/spec/patterns/examples/SBCL_comparison"
PIN = json.loads((HERE / "toolchain.json").read_text(encoding="utf-8"))
STAGE = ROOT / PIN["stage"]
SETTINGS = json.loads((ROOT / "build2/lmx_dev/config.json").read_bytes())
RUNTIME_LABEL = "runtime-rebuild"
GCC = Path("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_inputs():
    for name, expected in PIN["sha256"].items():
        assert digest(STAGE / name) == expected, name
    manifest = ROOT / PIN["stageManifest"]
    assert digest(manifest) == PIN["stageManifestSha256"], manifest
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        expected[name] = checksum
    actual = {path.relative_to(STAGE).as_posix(): digest(path) for path in (STAGE / "src").rglob("*")
              if path.is_file()}
    assert actual == expected, "The accepted source stage differs from its manifest"


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_application(app):
    build = app / "build"
    build.mkdir()
    l2 = app / "verify_manifest.lm2"
    l1 = build / "verify_manifest.lm1"
    header = build / "verify_manifest.h.lm1"
    c_file = build / "verify_manifest.c"
    binary = app / "lmx package/tools/verify_manifest.exe"
    frontend = STAGE / PIN["frontend"]
    backend = [STAGE / PIN["backend"], "--unit-root", build]
    steps = [
        ([frontend, "0", "entry", "0", "--", "--library", "--machine", "main", "--header", header,
          l2, *(STAGE / name for name in PIN["parts"]), "l2src/convert.lm2", "l2src/primitive.lm2", l1],
         app / "src"),
        ([*backend, header.name, "verify_manifest.lm1.h"], build),
        ([*backend, l1.name, c_file.name], build),
        ([GCC, "-std=gnu11", "-O2", "-Werror=implicit-function-declaration", "-Werror=incompatible-pointer-types",
          c_file, "-o", binary, "-lshell32"], build),
    ]
    started = time.time()
    for argv, cwd in steps:
        print(subprocess.list2cmdline([str(word) for word in argv]), flush=True)
        subprocess.run(argv, cwd=cwd, check=True)
    return binary, started, time.time()


def replay(app):
    binary, build_start, build_end = build_application(app)
    original = [sys.executable, "-X", "utf8", "-B", app / "python package/tools/verify_manifest.py"]
    reports = []

    def compare(label, args, expected=None):
        old = subprocess.run([*original, *args], cwd=app, capture_output=True)
        new = subprocess.run([binary, *args], cwd=app, capture_output=True)
        for tag, result in (("python", old), ("l2", new)):
            (app / f"{label}.{tag}.stdout").write_bytes(result.stdout)
            (app / f"{label}.{tag}.stderr").write_bytes(result.stderr)
        rc = new.returncode
        assert rc == old.returncode and (expected is None or rc == expected), (label, old.returncode, rc)
        assert old.stdout == new.stdout and old.stderr == new.stderr, label
        report = json.loads(new.stdout)
        reports.append({"case": label, "exitCode": rc, **report,
                        "stdoutSha256": hashlib.sha256(new.stdout).hexdigest()})
        print(f"{label}: {report['package_files']} rows, {len(report['mismatches'])} mismatches, exit {rc}, byte equal",
              flush=True)

    compare("published-package", [], 0)
    compare("external-spec", ["--spec-root", str(app / "snapshotted spec")])
    saved = {}
    try:
        for name in ("python package", "lmx package"):
            overwritten = app / name / "COMMON_LISP_COVERAGE.csv"
            missing = app / name / "SOURCE_INVENTORY.json"
            saved[overwritten] = overwritten.read_bytes()
            saved[missing] = missing.read_bytes()
            overwritten.write_bytes(saved[overwritten] + b"sandbox mutation\n")
            missing.unlink()
        compare("tampered-package", [], 1)
    finally:
        for path, data in saved.items():
            path.write_bytes(data)
    assert reports[-1]["mismatches"] == ["COMMON_LISP_COVERAGE.csv", "SOURCE_INVENTORY.json"]
    write_json(app / "receipt.json", {"application": digest(binary), "source": digest(app / "verify_manifest.lm2"),
                                      "compileStarted": build_start, "compileFinished": build_end, "cases": reports})


def prepare(run):
    app = run / "application"
    core = run / "core"
    shutil.copytree(STAGE / "src", app / "src")
    shutil.copytree(STAGE / "src", core / "src")
    shutil.copy2(PACKAGE / "tools/verify_manifest.lm2", app)
    old_tree = run / "baseline"
    relative_package = PACKAGE.relative_to(ROOT)
    archived = subprocess.check_output(["git", "archive", PIN["applicationBaseline"], "--",
                                        relative_package.as_posix()], cwd=ROOT)
    with tarfile.open(fileobj=io.BytesIO(archived)) as archive:
        archive.extractall(old_tree, filter="data")
    shutil.move(old_tree / relative_package, app / "python package")
    shutil.copytree(app / "python package", app / "lmx package")
    refs = json.loads((app / "python package/BASE_REFERENCES.json").read_bytes())["files"]
    observed = {}
    for item in refs:
        relative = item["path_relative_to_spec"]
        source = ROOT / "docs/spec" / relative
        target = app / "snapshotted spec" / relative
        if source.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            observed[relative] = digest(target)
        else:
            observed[relative] = None
    write_json(run / "inputs.json", {"acceptedRevision": PIN["acceptedRevision"], "toolchain": PIN["sha256"],
                                      "applicationBaseline": PIN["applicationBaseline"],
                                      "stageManifest": PIN["stageManifestSha256"],
                                      "originalScript": digest(app / "python package/tools/verify_manifest.py"),
                                      "manifest": digest(app / "python package/MANIFEST.sha256"),
                                      "referenceFiles": observed, "cc": digest(GCC)})
    return app, core


def verify():
    sys.path.insert(0, str(ROOT))
    from tools.lmx_dev.process import available_memory_mb, execute
    from tools.lmx_dev.runner import machine_lock

    verify_inputs()
    run = ROOT / "build2/application-script-sandbox/sbcl-manifest" / uuid.uuid4().hex[:12]
    app, core = prepare(run)
    print(f"Evidence: {run}", flush=True)
    command = [str(word) for word in (STAGE / PIN["tool"], "0", "entry", "0", "--", "build-runtime", ROOT, core,
                                     ROOT / PIN["base"], STAGE / PIN["frontend"], RUNTIME_LABEL)]
    environment = {**os.environ, "LC_ALL": "C"}
    cancel = Event()
    core_output = core / RUNTIME_LABEL
    started = time.time()
    with machine_lock(Path(SETTINGS["lock"]), [Path(p) for p in SETTINGS.get("busy_markers", [])]):
        available = available_memory_mb()
        assert available is None or available >= SETTINGS["operations"]["bootstrap:smoke"]["memory_start_mb"], available
        started = time.time()
        with ThreadPoolExecutor(max_workers=1) as pool:
            runtime = pool.submit(execute, command, core, environment, run / "build-runtime.log", 900, cancel,
                                  SETTINGS.get("memory_floor_mb", 0))
            try:
                deadline = time.monotonic() + 30
                while not (core_output / "record.txt").is_file():
                    assert not runtime.done() and time.monotonic() < deadline, "build-runtime failed to start"
                    time.sleep(.05)
                print("build-runtime is writing its private stage, launching application build", flush=True)
                outcome = subprocess.run(
                    [ROOT / "build2/lmx_dev/native/lmx-dev.exe", "--root", ROOT,
                     "sandbox-build", "--cwd", app, "--", sys.executable, "-B", HERE / "verify.py", "--application", app],
                    capture_output=True, text=True,
                )
                assert outcome.stdout, outcome.stderr
                result = json.loads(outcome.stdout)
                (run / "sandbox-run.json").write_text(outcome.stdout, encoding="utf-8")
                if "log" in result:
                    print(Path(result["log"]).read_text(encoding="utf-8", errors="replace"), end="", flush=True)
                assert outcome.returncode == 0 and result["result"] == "passed", result
                assert not runtime.done(), "build-runtime ended before the application finished"
            except BaseException:
                cancel.set()
                raise
            execution, code = runtime.result()
            finished = time.time()
    assert (execution, code) == ("completed", 0), (execution, code)
    app_result = json.loads((app / "receipt.json").read_bytes())
    assert started <= app_result["compileStarted"] < app_result["compileFinished"] < finished
    verify_inputs()
    write_json(run / "receipt.json", {**app_result, "kernelCommand": command, "kernelStarted": started,
                                      "kernelFinished": finished, "kernelExitCode": code,
                                      "kernelDriver": digest(core_output / "driver.o"),
                                      "kernelObserver": digest(core_output / "driver-observe.o"),
                                      "sandboxLog": result["log"], "timeUtc": datetime.now(timezone.utc).isoformat()})
    print(f"PASS 3 parity cases and a real overlapping runtime build: {run / 'receipt.json'}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--application":
        replay(Path(sys.argv[2]))
    else:
        verify()
