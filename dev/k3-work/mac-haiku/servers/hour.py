#!/usr/bin/env python3
"""The hour of the two services, memory and not time: the documentation server (docs/runtime_server/native, GET /mcp) and the order
service (docs/com.mtk.map/http/orders, GET /orders/A17) on kernel 221 and on kernel 222, all four at once. One client asks each service
once a second for an hour. The resident memory (RSS) of each process is read once a second; every five minutes a row goes to table.tsv;
the peaks, the present values and the trend (least squares, MiB per hour) go to summary.txt.

Usage (through the memory window, see README.md beside this file):
  python3 -B dev/k3-work/mac-haiku/servers/hour.py build/mac-haiku/servers OUT_NEW_FOLDER [MINUTES]
The first argument holds 221/ and 222/, each with doc/ and orders/ (the builds of build-pair.sh) and the exit files doc.exit, orders.exit.
Exit 0 when all four processes stayed alive to the end; 1 when one died; 2 when a build is missing or failed.
"""
import os
import re
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

PORT_RE = re.compile(r"(?:127\.0\.0\.1:|port[^0-9\n]{0,30})(\d{2,5})", re.I)
SERVICES = [
    # name, kernel, kind, path asked each second
    ("doc221", "221", "doc", "/mcp"),
    ("orders221", "221", "orders", "/orders/A17"),
    ("doc222", "222", "doc", "/mcp"),
    ("orders222", "222", "orders", "/orders/A17"),
]


def ask(url, method="GET", data=None, headers=None):
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=10) as answer:
            answer.read(65536)
            return answer.status
    except urllib.error.HTTPError as error:
        return error.code
    except Exception as error:  # the service did not answer: recorded, not hidden
        return "error:" + type(error).__name__


def rss_kb(pid):
    text = subprocess.run(["ps", "-o", "rss=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
    return int(text) if text.isdigit() else None


def slope_per_hour(points):
    """Least squares slope of (minute, MiB) points, in MiB per hour."""
    n = len(points)
    if n < 2:
        return float("nan")
    mx = sum(m for m, _ in points) / n
    my = sum(v for _, v in points) / n
    den = sum((m - mx) ** 2 for m, _ in points)
    return 60.0 * sum((m - mx) * (v - my) for m, v in points) / den if den else float("nan")


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        return 2
    base = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    minutes = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
    if out.exists():
        print(f"exists: {out}", file=sys.stderr)
        return 2
    plan = []
    for name, kernel, kind, path in SERVICES:
        folder = base / kernel / kind
        status = (base / kernel / f"{kind}.exit")
        if not status.is_file() or not status.read_text().strip().endswith(" 0"):
            print(f"{name}: build not finished or failed ({status})", file=sys.stderr)
            return 2
        if not (folder / "product" / "lmx").is_file():
            print(f"{name}: no product at {folder / 'product' / 'lmx'}", file=sys.stderr)
            return 2
        plan.append((name, kernel, kind, path, folder))
    out.mkdir(parents=True)

    procs, ports, logs = {}, {}, {}
    for name, kernel, kind, path, folder in plan:
        proc = subprocess.Popen(["./product/lmx"], cwd=str(folder), stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        procs[name] = proc
        logs[name] = open(out / f"{name}.log", "w", encoding="utf-8", errors="replace")

        def reader(name=name, proc=proc):
            for raw in iter(proc.stdout.readline, b""):
                line = raw.decode("utf-8", "replace")
                logs[name].write(line)
                logs[name].flush()
                if name not in ports:
                    found = PORT_RE.search(line)
                    if found:
                        ports[name] = int(found.group(1))
        threading.Thread(target=reader, daemon=True).start()

    deadline = time.monotonic() + 90
    while time.monotonic() < deadline and len(ports) < len(plan):
        if any(p.poll() is not None for p in procs.values()):
            break
        time.sleep(0.5)
    missing = [name for name, *_ in plan if name not in ports]
    if missing:
        print(f"no port printed by {missing}; see the logs in {out}", file=sys.stderr)
        for p in procs.values():
            p.kill()
        return 2

    # the order that the client reads: one order is written once, then read each second
    base_url = {name: f"http://127.0.0.1:{ports[name]}" for name in ports}
    for name, kernel, kind, path, folder in plan:
        if kind == "orders":
            code = ask(base_url[name] + "/orders", "POST", b"id=A17&sku=BOOK&qty=2",
                       {"Content-Type": "application/x-www-form-urlencoded"})
            logs[name].write(f"# POST /orders at start: {code}\n")

    samples = {name: [] for name, *_ in plan}  # (seconds, KB or None)
    answers = {name: {} for name, *_ in plan}  # status -> count
    alive = {name: True for name, *_ in plan}
    rows = []
    start = time.monotonic()
    end = start + minutes * 60
    next_tick = start
    next_row = start
    load = []
    while True:
        now = time.monotonic()
        if now >= end:
            break
        t = now - start
        for name, kernel, kind, path, folder in plan:
            proc = procs[name]
            if proc.poll() is not None:
                if alive[name]:
                    alive[name] = False
                    logs[name].write(f"# died at {t:.0f} s with code {proc.returncode}\n")
                samples[name].append((t, None))
                continue
            samples[name].append((t, rss_kb(proc.pid)))
            code = ask(base_url[name] + path)
            answers[name][code] = answers[name].get(code, 0) + 1
        load.append(os.getloadavg()[0])
        if now >= next_row:
            cells = []
            for name, *_ in plan:
                last = samples[name][-1][1] if samples[name] else None
                cells.append("" if last is None else f"{last / 1024:.1f}")
            rows.append((int(t // 60), cells, round(sum(load[-60:]) / len(load[-60:]), 2)))
            next_row += 300
        next_tick += 1
        time.sleep(max(0.0, next_tick - time.monotonic()))

    for name, proc in procs.items():
        if proc.poll() is None:
            proc.send_signal(signal.SIGTERM)
    for name, proc in procs.items():
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
    for f in logs.values():
        f.close()

    names = [name for name, *_ in plan]
    with open(out / "table.tsv", "w", encoding="utf-8") as table:
        table.write("minute\t" + "\t".join(f"{n}_MiB" for n in names) + "\tload1_mean_last_min\n")
        for minute, cells, mean_load in rows:
            table.write(f"{minute}\t" + "\t".join(cells) + f"\t{mean_load}\n")
    with open(out / "summary.txt", "w", encoding="utf-8") as summary:
        summary.write(f"minutes: {minutes}; samples per process: {len(samples[names[0]])}\n")
        for name in names:
            known = [(t, kb / 1024) for t, kb in samples[name] if kb is not None]
            if not known:
                summary.write(f"{name}: no sample\n")
                continue
            peak = max(v for _, v in known)
            first = known[0][1]
            last = known[-1][1]
            later = [(t / 60, v) for t, v in known if t >= 300]
            summary.write(f"{name}: first {first:.1f} MiB; present {last:.1f} MiB; peak {peak:.1f} MiB; "
                          f"trend after 5 min {slope_per_hour(later):.2f} MiB per hour; answers {answers[name]}; "
                          f"alive at end {alive[name]}\n")
        summary.write(f"load average, mean over the run: {sum(load) / len(load):.2f} (the machine has the cores of the window)\n")
    print(f"done: {out}")
    return 0 if all(alive.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
