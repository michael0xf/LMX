#!/usr/bin/env python3
"""Inspect/build an explicitly pinned historical L2 machine seed, without editing sources.

This is a bootstrap investigation tool, not current LMX acceptance.  It reads
existing Git objects only; it neither fetches history nor selects a revision.
All generated files go into a caller-selected new directory.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import time


ROOT = Path(__file__).resolve().parents[3]
FLAGS = ["-std=c99", "-Wall", "-Wextra", "-Wpedantic",
         "-Werror=incompatible-pointer-types", "-Werror=discarded-qualifiers",
         "-Werror=implicit-function-declaration", "-Werror=implicit-int",
         "-D_POSIX_C_SOURCE=200809L"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("revision")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--cc", default=os.environ.get("LM_CC", "gcc"))
    ap.add_argument("--normalize-pointer-truth", action="store_true",
                    help="Record/apply the one historical pointer-to-int truth-value repair in staged L1 source")
    args = ap.parse_args()
    revision = subprocess.check_output(["git", "rev-parse", args.revision + "^{commit}"], cwd=ROOT, text=True).strip()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    logs = out / "logs"; logs.mkdir()
    original = out / "original"; original.mkdir()
    stage = out / "src"; stage.mkdir()
    headers = out / "headers"; headers.mkdir()
    commands = []
    receipt = {"revision": revision, "scope": "historical initial machine producer only", "commands": commands}

    def run(label: str, cmd: list[str], cwd: Path = stage, expected: int = 0):
        start = time.monotonic()
        p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180)
        log = logs / (label + ".log"); log.write_bytes(p.stdout)
        commands.append({"label": label, "argv": cmd, "cwd": str(cwd), "exit": p.returncode,
                         "seconds": round(time.monotonic() - start, 3), "log": str(log.relative_to(out))})
        print(f"{label}: exit {p.returncode}", flush=True)
        if p.returncode != expected:
            raise RuntimeError(f"{label}: expected {expected}, received {p.returncode}; {log}")
        return p.stdout

    def write_receipt(status: str, error: str = ""):
        receipt.update(status=status, error=error)
        receipt["outputs"] = [{"path": str(p.relative_to(out)), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                              for p in sorted(out.rglob("*")) if p.is_file() and "original" not in p.relative_to(out).parts]
        (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")

    try:
        names = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", revision], cwd=ROOT, text=True).splitlines()
        roots = [p for p in ["lm1/build", "l1src", "dev/l2src_sandbox", "l2src"]
                 if any(n.startswith(p + "/") for n in names)]
        archive = subprocess.check_output(["git", "archive", revision, "--", *roots], cwd=ROOT)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tf:
            for member in tf:
                if not member.isfile():
                    continue
                dest = original / member.name
                if not dest.resolve().is_relative_to(original.resolve()):
                    raise ValueError("Unsafe archived path")
                dest.parent.mkdir(parents=True, exist_ok=True)
                with tf.extractfile(member) as source:
                    dest.write_bytes(source.read())
        # The period harness stages the sandbox's flat L1 units and its own l1src.
        # Missing sandbox declarations remain missing, rather than being fabricated.
        sandbox = original / "dev/l2src_sandbox"
        for directory in [stage / "l1src", stage / "l2src"]:
            directory.mkdir()
        for p in (original / "l1src").glob("*.lm1"):
            shutil.copyfile(p, stage / "l1src" / p.name)
        for p in sandbox.glob("*.lm1"):
            shutil.copyfile(p, stage / "l2src" / p.name)
        for p in (sandbox / "l1src").glob("*"):
            if p.is_file():
                shutil.copyfile(p, stage / "l1src" / p.name)
        if args.normalize_pointer_truth:
            target = stage / "l2src/l2trans.lm1"
            before = target.read_text()
            old = "compatible: l2_convert_hit(l2_prim_code_name(plan\\source_ft), l2_prim_code_name(target))"
            new = "compatible: (l2_convert_hit(l2_prim_code_name(plan\\source_ft), l2_prim_code_name(target)) != 0)"
            if before.count(old) != 1:
                raise RuntimeError("The approved historical pointer-truth site is not unique")
            after = before.replace(old, new)
            target.write_text(after)
            patch = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                               "a/dev/l2src_sandbox/l2trans.lm1", "b/dev/l2src_sandbox/l2trans.lm1"))
            (out / "pointer_truth.patch").write_text(patch)
            receipt["staged_source_repair"] = {"path": "l2src/l2trans.lm1", "reason": "portable explicit truth value of char* result",
                                               "before_sha256": hashlib.sha256(before.encode()).hexdigest(),
                                               "after_sha256": hashlib.sha256(after.encode()).hexdigest(),
                                               "patch": "pointer_truth.patch"}
        seed = original / "lm1/build/l1trans.lm1.c"
        b0 = out / "l1trans"
        run("build_b0", [args.cc, *FLAGS, "-I", str(original), "-I", str(original / "lm1/build"), str(seed), "-o", str(b0)])
        trans_src = stage / "l2src/l2trans.lm1"
        receipt["has_machine_switch"] = '"--machine"' in trans_src.read_text()
        if not receipt["has_machine_switch"]:
            raise RuntimeError("The pinned frontend has no --machine switch")
        run("translate_frontend", [str(b0), "l2src/l2trans.lm1", str(out / "l2trans.c")])
        run("translate_libc", [str(b0), "l2src/l2_libc.lm1", str(out / "l2_libc.c")])
        # Translate precisely the generated headers the C actually includes.
        done = set()
        pending = [out / "l2trans.c", out / "l2_libc.c"]
        while pending:
            cfile = pending.pop()
            for name in re.findall(r'^\s*#\s*include\s+"([^"\n]+)"', cfile.read_text(), re.M):
                if name in done:
                    continue
                done.add(name)
                if not name.endswith(".lm1.h"):
                    continue
                logical = name[:-len(".lm1.h")] + ".h.lm1"
                src = stage / logical
                if not src.is_file():
                    raise RuntimeError(f"Missing generated header source: {logical}")
                dst = headers / name; dst.parent.mkdir(parents=True, exist_ok=True)
                run("header_" + name.replace("/", "_"), [str(b0), logical, str(dst)])
                pending.append(dst)
        exe = out / "l2trans"
        run("build_frontend", [args.cc, *FLAGS, "-I", str(headers), "-I", str(stage), "-I", str(original / "lm1/build"),
                              str(out / "l2trans.c"), str(out / "l2_libc.c"), "-o", str(exe)])
        run("usage", [str(exe)], expected=1)
        probe = stage / "probe.lm2"
        probe.write_text("fn: seed_increment (int: n) int\n    return: n + 1\nend: seed_increment\n")
        run("machine_emit", [str(exe), "--library", "--machine", "seed_increment", "--header", str(stage / "probe.h.lm1"),
                             "probe.lm2", str(stage / "probe.lm1")])
        run("machine_header", [str(b0), "probe.h.lm1", str(headers / "probe.lm1.h")])
        run("machine_c", [str(b0), "probe.lm1", str(out / "probe.c")])
        (out / "probe_driver.c").write_text("int seed_increment(int);\nint main(void) { return seed_increment(41) == 42 ? 0 : 1; }\n")
        run("machine_link", [args.cc, *FLAGS, "-I", str(headers), "-I", str(stage), str(out / "probe.c"),
                             str(out / "probe_driver.c"), "-o", str(out / "probe")])
        run("machine_run", [str(out / "probe")])
        write_receipt("HISTORICAL_MACHINE_SEED_PASS")
        return 0
    except Exception as exc:
        write_receipt("BLOCKED", str(exc))
        print(str(exc), flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
