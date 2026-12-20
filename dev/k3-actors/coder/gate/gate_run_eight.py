"""The second half of the gate of a series (gate_batch.py translated the eight cases on both sides; gate_batch.py --compare found the C
different): the C of each case on each side is compiled on WSL by the pinned TinyCC and run there with the root of its own checkout, one
native at a time, and the exit and the output of the two sides are compared. An equal exit and an equal output is what «it changes
nothing for the others» asks of a native; the C itself is not equal where the series adds a record, a comment or a reached method to the
kernel (the definitions of the layout, the tables of the sources' comments and positions, the numbering of the objects).

Usage: python gate_run_eight.py <run folder before> <checkout before> <run folder after> <checkout after> [<out folder>]
The binaries and the outputs go to /tmp/k3-coder-gate/eight of the VM; the outputs and the comparison to <out folder>/eight-runs.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys

DISTRO = "Ubuntu"
HERE = Path(__file__).resolve().parent
VM = "/tmp/k3-coder-gate/eight"
EIGHT = ["s191t_callback", "s191t_executor_mail", "s191t_mail", "s191t_running", "s191t_thread", "s191t_translation_service_start",
         "s191t_recipe", "s191t_platform_file"]


def in_vm(path: Path) -> str:
    text = str(path.resolve())
    return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"


def wsl(script: str, *arguments: str) -> tuple[int, str]:
    done = subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "sh", in_vm(HERE / script), *arguments],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    return done.returncode, done.stdout + done.stderr


def vm_read(path: str) -> str:
    return subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "cat", path], capture_output=True, text=True, encoding="utf-8",
                          errors="replace").stdout


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def main() -> int:
    if len(sys.argv) < 5:
        print(__doc__.split("\n")[0])
        return 2
    runs = {"before": Path(sys.argv[1]).resolve(), "after": Path(sys.argv[3]).resolve()}
    roots = {"before": Path(sys.argv[2]).resolve(), "after": Path(sys.argv[4]).resolve()}
    out = Path(sys.argv[5]).resolve() / "eight-runs" if len(sys.argv) > 5 else Path(sys.argv[1]).resolve().parent / "eight-runs"
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run(["wsl.exe", "-d", DISTRO, "--exec", "mkdir", "-p", VM], capture_output=True)
    same = 0
    for tag in EIGHT:
        row = {}
        for side in ("before", "after"):
            files = sorted(runs[side].glob(f"*/{tag}/output.c")) + sorted(runs[side].glob(f"{tag}/output.c"))
            if len(files) != 1:
                row[side] = {"exit": None, "text": "", "note": "no output.c"}
                continue
            binary = f"{VM}/{side}_{tag}.bin"
            code, said = wsl("thread_gate_wsl.sh", "compile", in_vm(files[0]), binary, f"{VM}/{side}_{tag}.cc.log")
            if code != 0:
                row[side] = {"exit": None, "text": "", "note": "compile exit %d: %s" % (code, said[-300:])}
                continue
            code, said = wsl("thread_gate_wsl.sh", "run", binary, in_vm(roots[side]), f"{VM}/{side}_{tag}.out")
            text = vm_read(f"{VM}/{side}_{tag}.out")
            (out / f"{side}_{tag}.out").write_text(text, encoding="utf-8", newline="\n")
            said_exit = said.strip().split("\n")[-1] if said.strip() else ""
            row[side] = {"exit": said_exit.replace("run exit ", ""), "text": text, "note": ""}
        equal = row["before"]["exit"] == row["after"]["exit"] and row["before"]["text"] == row["after"]["text"] and row["before"]["exit"] is not None
        same += equal
        print("%-36s exit %s / %s; output %s / %s; %s %s %s" % (
            tag, row["before"]["exit"], row["after"]["exit"], sha(row["before"]["text"]), sha(row["after"]["text"]),
            "THE SAME" if equal else "DIFFERS", row["before"]["note"], row["after"]["note"]), flush=True)
        if not equal and row["before"]["text"] != row["after"]["text"]:
            a, b = row["before"]["text"].split("\n"), row["after"]["text"].split("\n")
            for number, (x, y) in enumerate(zip(a, b), 1):
                if x != y:
                    print("      first difference at output line %d:\n        before: %s\n        after:  %s" % (number, x[:200], y[:200]))
                    break
            else:
                print("      the outputs are equal in their common lines; lengths %d and %d" % (len(a), len(b)))
    print("%d of %d natives with the same exit and the same output on both sides" % (same, len(EIGHT)))
    return 0 if same == len(EIGHT) else 1


if __name__ == "__main__":
    sys.exit(main())
