#!/usr/bin/env python3
# mac-sonnet: where the start's time goes when the product's text holds some two thousand native rows (opus, 23 December). The tool of seed/linux is compiled once and
# given three texts beside it: its own; with the rows of mac's lines.py but no `@` (read, nothing resolved); with the rows as they are (read and resolved). It is run
# with no launch values, so it starts and ends. Prints the median of N runs of each. From the root of the checkout, through the window tool; output in
# build/mac-sonnet/start/, removed by the script.
import os, re, resource, shutil, statistics, subprocess, sys, time
from pathlib import Path

root = Path.cwd()
out = root / "build/mac-sonnet/start"
tcc = Path.home() / ".local/opt/lmx-tcc-mac/bin/tcc"
runs = int(sys.argv[1]) if len(sys.argv) > 1 else 40
shutil.rmtree(out, ignore_errors=True)
out.mkdir(parents=True)
base = out / "plain"
subprocess.run([str(tcc), "-pthread", "-D_GNU_SOURCE", "-o", str(base), str(root / "seed/linux/lmx.c")], check=True)
shutil.copy(root / "seed/linux/lmx.lmx", out / "plain.lmx")
subprocess.run([sys.executable, "-B", str(root / "dev/k3-work/mac/native-measure/lines.py"), str(out / "plain.lmx"), str(out / "resolved.lmx")], check=True)
rows = (out / "resolved.lmx").read_text(encoding="utf-8")
head, block = rows.rsplit("\nnatives:\n", 1)
(out / "read.lmx").write_text(head + "\nnatives:\n" + block.replace("(@", "("), encoding="utf-8")
for name in ("read", "resolved"):
    shutil.copy(base, out / name)


def once(name):
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    started = time.monotonic()
    done = subprocess.run([str(out / name)], capture_output=True)
    wall = time.monotonic() - started
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    return done.returncode, after.ru_utime - before.ru_utime + after.ru_stime - before.ru_stime, wall, done.stdout[-200:] + done.stderr[-200:]


results = {name: [] for name in ("plain", "read", "resolved")}
for i in range(runs):
    for name in results:
        results[name].append(once(name))
for name, got in results.items():
    codes = sorted({code for code, *_ in got})
    print(f"{name}: exit {codes}; cpu {statistics.median(g[1] for g in got):.4f} s; wall {statistics.median(g[2] for g in got):.4f} s; "
          f"text {(out / (name + '.lmx')).stat().st_size} bytes")
    if name != "plain":
        print("   said:", got[0][3].decode("utf-8", "replace").strip().replace("\n", " | ")[:200])
shutil.rmtree(out)
