"""The native gate of a change to the kernel: the natives of a list, each translated by the service of a checkout, compiled
on WSL by the pinned TinyCC and run there; exit and output kept, to be compared before and after the change.

Usage: python thread_gate.py <checkout> <tag> [--with-packages] [--lanes N] [--out <folder>]

`<tag>` names the side (before, after). The list is the six natives of the Thread that helper ran for the gate of the
callback change (callback, executor_mail, mail, running, thread, translation_service_start); --with-packages adds the two
tests of the packages of the build tool (recipe, platform_file), which stand only where those are in the checkout.
`--lanes N` translates N cases at once: the service admits them by memory (its slots). Nothing is written into the
checkout: the configuration of a run, the logs and the results go to <out> (by default a folder of the user's temporary
folder, named lmx-coder-gate); the binaries and the outputs of the natives go to /tmp/k3-coder-gate of the VM.
A window of the coordinator (haiku) is asked for before a run: about 700 MiB on Windows by lane, 400 MiB on WSL.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

DISTRO = "Ubuntu"
WSL_FOLDER = "/tmp/k3-coder-gate"
HERE = Path(__file__).resolve().parent
THREAD = [("callback", r"CallbackCheck\check\run", "tests/callback.lm2"),
          ("executor_mail", r"ExecutorMailCheck\run", "tests/executor_mail.lm2"),
          ("mail", r"MailCheck\run", "tests/mail.lm2"),
          ("running", r"RunningCheck\run", "tests/running.lm2"),
          ("thread", r"ThreadCheck\run", "tests/thread.lm2"),
          ("translation_service_start", r"TranslationServiceStartCheck\run", "tests/translation_service_start.lm2")]
PACKAGES = [("recipe", r"RecipeCheck\run", "tests/recipe.lm2"),
            ("platform_file", r"PlatformFileCheck\run", "tests/platform_file.lm2")]
# the test program of the walk of the unit: run over every module of the kernel (--shadow), before and after a change of the walk
SHADOW = [("walk_shadow", r"WalkShadow\run", "tests/walk_shadow.lm2")]
RECEIPT = re.compile(r'"receipt":\s*"([^"]+)"')


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def wsl(*arguments: str, script: str = "thread_gate_wsl.sh") -> subprocess.CompletedProcess:
    return subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE / script), *arguments],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def one(checkout: Path, config: Path, out: Path, name: str, entry: str, source: str, script: str = "thread_gate_wsl.sh", extra=()) -> dict:
    """Translate, compile and run one case; what happened, with exit and output."""
    row = {"name": name, "entry": entry}
    done = subprocess.run([sys.executable, "-B", str(checkout / "tools/lmx_dev/entry.py"), "--root", str(checkout),
                           "--config", str(config), "check", f"lmx-dev/kernel-3/{source}", "--phase", "translate",
                           "--entry", entry], cwd=str(checkout), capture_output=True, text=True, encoding="utf-8",
                          errors="replace")
    (out / f"{name}.translate.json").write_text(done.stdout, encoding="utf-8")
    (out / f"{name}.translate.err").write_text(done.stderr, encoding="utf-8")
    found = RECEIPT.search(done.stdout)
    if done.returncode != 0 or not found:
        row.update(step="translate", exit=done.returncode, output=None)
        return row
    run = (checkout / found.group(1)).parent
    c_file = run / "output.c"
    if not c_file.is_file():
        row.update(step="translate", exit=done.returncode, output="no output.c in " + str(run))
        return row
    answer = json.loads(done.stdout)
    row.update(seconds=answer.get("durationSeconds"), peakRssMiB=answer.get("peakRssMiB"), run=run.name,
               cSha256=hashlib.sha256(c_file.read_bytes()).hexdigest()[:16])
    binary = f"{WSL_FOLDER}/{name}.bin"
    compiled = wsl("compile", in_vm(c_file), binary, f"{WSL_FOLDER}/{name}.cc.log", script=script)
    if compiled.returncode != 0:
        log = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", f"{WSL_FOLDER}/{name}.cc.log"], capture_output=True,
                             text=True, encoding="utf-8", errors="replace").stdout
        row.update(step="compile", exit=compiled.returncode, output=log[-2000:])
        return row
    ran = wsl("run", binary, in_vm(checkout), f"{WSL_FOLDER}/{name}.out", *extra, script=script)
    text = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", f"{WSL_FOLDER}/{name}.out"], capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout
    (out / f"{name}.out").write_text(text, encoding="utf-8", newline="\n")
    said = re.search(r"run exit (-?\d+)", ran.stdout)
    row.update(step="run", exit=int(said.group(1)) if said else None, outputSha256=digest(text), output=text[-3000:])
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("checkout", type=Path)
    parser.add_argument("tag")
    parser.add_argument("--with-packages", action="store_true")
    parser.add_argument("--lanes", type=int, default=2)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--only", action="append", default=[], help="run the named cases alone (repeatable)")
    parser.add_argument("--env", action="append", default=[], metavar="KEY=VALUE",
                        help="one more value of the environment of every run (repeatable)")
    parser.add_argument("--modules", action="store_true",
                        help="the runs also receive LMX_KERNEL_TEST_MODULES: every .lm2 of kernel/ and tests/ of the checkout, as the checker gives it")
    parser.add_argument("--case", action="append", default=[], metavar="NAME=ENTRY=SOURCE",
                        help="a case outside the lists: its name, its entry and its source below lmx-dev/kernel-3 (repeatable); "
                             "the given cases replace the lists")
    parser.add_argument("--shadow", action="store_true",
                        help="the test program of the walk of the unit alone (tests/walk_shadow.lm2), run over every module of the kernel")
    args = parser.parse_args()
    checkout = args.checkout.resolve()
    out = (args.out or Path(tempfile.gettempdir()) / "lmx_coder_assemble" / "gate").resolve() / args.tag
    out.mkdir(parents=True, exist_ok=True)
    extra = list(args.env)
    subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "mkdir", "-p", WSL_FOLDER], capture_output=True)
    build = checkout / "build/lmx_dev"
    build.mkdir(parents=True, exist_ok=True)
    config = out / "source-check.config.json"
    config.write_text(json.dumps({"version": 1, "runs": str(build / "runs"), "lock": str(build / "machine.lock.d"),
                                  "busy_markers": [], "memory_start_mb": 0, "memory_floor_mb": 0,
                                  "bootstrapSourceChecks": {"enabled": True, "timeout": 3600, "keepRuns": 20}}, indent=2),
                      encoding="utf-8")
    cases, script = THREAD + (PACKAGES if args.with_packages else []), "thread_gate_wsl.sh"
    if args.shadow:
        cases, script = SHADOW, "shadow_run_wsl.sh"
    if args.case:
        named = []
        for item in args.case:
            name, entry, source = item.split("=", 2)
            named.append((name, entry.replace("~", chr(92)), source))
        cases = named
    if args.only:
        cases = [case for case in cases if case[0] in args.only]
    if args.modules:
        tree = checkout / "lmx-dev/kernel-3"
        modules = [p.relative_to(checkout).as_posix() for part in ("kernel", "tests") for p in sorted((tree / part).glob("*.lm2"))]
        extra.append("LMX_KERNEL_TEST_MODULES=" + ";".join(modules))
    revision = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    print(f"{args.tag}: {checkout} at {revision[:9]}; {len(cases)} cases; {args.lanes} lanes; results in {out}", flush=True)
    with ThreadPoolExecutor(max_workers=max(1, args.lanes)) as pool:
        rows = list(pool.map(lambda case: one(checkout, config, out, *case, script=script, extra=extra), cases))
    (out / "results.json").write_text(json.dumps({"tag": args.tag, "checkout": str(checkout), "revision": revision,
                                                   "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    for row in rows:
        print("%-27s %-9s exit=%s %s %s" % (row["name"], row["step"], row.get("exit"), row.get("outputSha256", ""),
                                             "" if row["step"] == "run" else str(row.get("output"))[-300:].replace("\n", " | ")))
    return 0 if all(row["step"] == "run" for row in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
