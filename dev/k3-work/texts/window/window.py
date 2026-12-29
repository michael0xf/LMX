#!/usr/bin/env python3
"""The windows of this Mac: a run is started through here, waits for its turn and starts when it fits.

    python3 dev/k3-work/texts/window/window.py run --jobs 3 --minutes 25 "examples: the acceptance" -- sh …
    python3 dev/k3-work/texts/window/window.py list

--jobs is how many processes the run keeps busy at once (its own `--jobs N`; 1 for the generations and for a single case),
--minutes how long it takes, about. A run starts when the jobs of all runs together stay within the cores of the machine and
its memory (--mib, else 220 MiB for a job) fits into what is free, with a reserve. The order is that of arrival; a run of at
most 5 minutes may go before a longer one that does not fit yet. More than half of the machine's memory for one run is refused. The exit is that of the command. A run that dies gives its
window back by itself: each one holds a lock on its own ticket, and the system lets go of it. Nobody writes START or DONE.

--drop FOLDER (repeatable) deletes that folder when the command ends. Only a folder strictly inside build/<agent>/ of this
checkout (the agent is the word before the colon of the name) or strictly inside a session's scratchpad is accepted, and never
a link. A run whose build/<agent>/ is over 3 GiB is refused until its finished runs are cleared. `list` shows the build folders
of all agents and the temporary folders over 1 GiB. The sizes are measured at most every ten minutes.
"""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time

PLACE = Path(os.environ.get("LMX_WINDOW_DIR") or Path.home() / ".cache" / "lmx-window")
CORES = int(os.environ.get("LMX_WINDOW_JOBS") or os.cpu_count() or 4)
JOB_MIB, RESERVE_MIB, SHORT_MINUTES, PAUSE = 220, 512, 5, 2.0
DISK_MIB = 3072
BUILD_LIMIT_MIB = int(os.environ.get("LMX_WINDOW_BUILD_LIMIT_MIB") or 3072)
SIZE_TTL = 600
REPORT_TTL = 3600
REPO = Path(os.environ.get("LMX_WINDOW_REPO") or Path(__file__).resolve().parents[4])
SESSIONS = Path("/private/tmp/claude-501/s")
LMX_TEMP = Path("/private/tmp")
# the most one run can ask for: half of the machine's memory, since the system and the sessions hold the rest. More would never fit
MOST_MIB = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") // (1024 * 1024) // 2


def free_mib():
    """What macOS can give without swapping: the free, the speculative and the inactive pages."""
    text = subprocess.run(["vm_stat"], capture_output=True, text=True, check=True).stdout
    page = int(re.search(r"page size of (\d+)", text).group(1))
    pages = sum(int(re.search(rf"Pages {name}:\s+(\d+)", text).group(1)) for name in ("free", "speculative", "inactive"))
    return pages * page // (1024 * 1024)


def disk_mib():
    """What the disk of the checkout has left: on 23 December it ran full, and every build ended with «no C»."""
    return shutil.disk_usage(os.path.dirname(os.path.abspath(__file__))).free // (1 << 20)


def tree_mib(pid):
    """The memory of a process and of all under it, now."""
    rows = [line.split() for line in subprocess.run(["ps", "-axo", "pid=,ppid=,rss="], capture_output=True, text=True).stdout.splitlines()]
    under, size = {}, {}
    for own, parent, rss in rows:
        under.setdefault(int(parent), []).append(int(own))
        size[int(own)] = int(rss)
    total, left = 0, [pid]
    while left:
        one = left.pop()
        total += size.get(one, 0)
        left += under.get(one, [])
    return total // 1024


class Desk:
    """The one lock under which tickets are read and changed."""
    def __enter__(self):
        PLACE.mkdir(parents=True, exist_ok=True)
        self.file = open(PLACE / "desk.lock", "a")
        fcntl.flock(self.file, fcntl.LOCK_EX)
        return self

    def __exit__(self, *_):
        self.file.close()


def tickets(own=None):
    """Every live ticket in the order of arrival; one whose owner is gone is taken away. Under the desk's lock."""
    found = []
    for path in sorted(PLACE.glob("*.ticket")):
        # a run that ends takes its ticket away without the desk's lock: a ticket may be gone between the listing and any step here
        try:
            if path != own:
                with open(path, "r+") as probe:
                    try:
                        fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BlockingIOError:
                        pass
                    else:
                        path.unlink(missing_ok=True)
                        continue
            found.append((path, json.loads(path.read_text(encoding="utf-8"))))
        except FileNotFoundError:
            continue
    return found


def write(path, record):
    """In place: the lock is on this very file."""
    with open(path, "r+", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False))
        file.truncate()


def why_not(own, mine, all_tickets):
    """The reason the run may not start now, or None."""
    disk = disk_mib()
    if disk < DISK_MIB:
        return f"the disk has {disk} MiB left and a run needs {DISK_MIB}: clear finished runs of your own"
    running = [r for p, r in all_tickets if r["state"] == "running"]
    # one that asks for more than can ever be free holds nobody up
    waiting = [(p, r) for p, r in all_tickets if r["state"] == "waiting" and p != own and r["mib"] <= MOST_MIB]
    # a run that a release waits for says URGENT in its name: it waits for the urgent ones before it alone, and every other run waits for it
    urgent = [r for p, r in waiting if "URGENT" in r["name"] and (p < own or "URGENT" not in mine["name"])]
    if urgent:
        return "before it waits: " + urgent[0]["name"]
    before = [r for p, r in waiting if p < own]
    if before and mine["minutes"] > SHORT_MINUTES and "URGENT" not in mine["name"]:
        return "before it waits: " + before[0]["name"]
    busy = sum(r["jobs"] for r in running)
    if running and busy + mine["jobs"] > CORES:
        return f"{busy} of {CORES} jobs are taken: " + "; ".join(r["name"] for r in running)
    # what the running ones have announced and not yet taken is no free memory
    owed = sum(max(0, r["mib"] - tree_mib(r["pid"])) for r in running)
    free = free_mib()
    if running and free - owed < mine["mib"] + RESERVE_MIB:
        return f"{free} MiB are free, {owed} of them promised; it needs {mine['mib']} and {RESERVE_MIB} in reserve"
    return None


def disk_kib(path):
    """What `du` counts under a path, in KiB; 0 where there is nothing."""
    if not os.path.lexists(path):
        return 0
    words = subprocess.run(["du", "-sk", str(path)], capture_output=True, text=True).stdout.split()
    return int(words[0]) if words else 0


def sizes_held():
    try:
        return json.loads((PLACE / "sizes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def cached(key, measure, now=None, anew=False, ttl=SIZE_TTL):
    """A figure measured at most every ttl seconds, or at once where anew is true. The figures are kept in the desk's place, in a file replaced whole.
    An old figure is dated anew BEFORE it is measured, so that the others who ask meanwhile get the old one and do not measure beside this one."""
    now = time.time() if now is None else now
    entry = sizes_held().get(key)
    if entry and not anew and now - entry["at"] < ttl:
        return entry["value"]
    if entry and not anew:
        keep_size(key, now, entry["value"])
    value = measure()
    keep_size(key, now, value)
    return value


def keep_size(key, now, value):
    held = sizes_held()
    held[key] = {"at": now, "value": value}
    PLACE.mkdir(parents=True, exist_ok=True)
    temp = PLACE / f"sizes.{os.getpid()}.tmp"
    temp.write_text(json.dumps(held, ensure_ascii=False), encoding="utf-8")
    os.replace(temp, PLACE / "sizes.json")


def measure_builds():
    """The build folder of each agent of this checkout, in KiB."""
    root = REPO / "build"
    if not root.is_dir():
        return {}
    return {one.name: disk_kib(one) for one in sorted(root.iterdir()) if one.is_dir() and not one.is_symlink()}


def measure_temps():
    """The temporary folders over 1 GiB: each session's scratchpad and the lmx-* folders of /private/tmp, as wholes and by their top entries."""
    found = {}
    for root in sorted(SESSIONS.glob("*/scratchpad")) + sorted(LMX_TEMP.glob("lmx-*")):
        if root.is_symlink() or not root.is_dir():
            continue
        whole = disk_kib(root)
        if whole > 1 << 20:
            found[str(root)] = whole
        for one in sorted(root.iterdir()):
            kib = disk_kib(one)
            if kib > 1 << 20:
                found[str(one)] = kib
    return found


def build_mib(agent, anew=False):
    """What build/<agent>/ of this checkout takes, in MiB; measured at most every SIZE_TTL seconds."""
    return cached(f"build/{agent}", lambda: disk_kib(REPO / "build" / agent), anew=anew) // 1024


def agent_of(name):
    """The agent a run is for: the word before the first colon of its name (`texts: …` is texts); None where there is none."""
    if ":" not in name:
        return None
    head = name.split(":", 1)[0].strip()
    return head if head and "/" not in head and head not in (".", "..") else None


def drop_check(text, agent):
    """The folder a run may delete when it ends, or the reason it may not: a folder strictly inside build/<agent>/ of this checkout
    or strictly inside a session's scratchpad, with no link anywhere on the way. Returns (path, None) or (None, reason)."""
    path = Path(os.path.abspath(text))
    for part in (path, *path.parents):
        if part.is_symlink():
            return None, f"{part} is a link, and a link is never deleted"
    if agent is not None and (REPO / "build" / agent) in path.parents:
        return path, None
    parts = path.parts
    if len(parts) >= 8 and parts[:5] == ("/", "private", "tmp", "claude-501", "s") and parts[6] == "scratchpad":
        return path, None
    return None, f"{text} is neither inside build/{agent or '<agent>'}/ of this checkout nor inside a session's scratchpad, deeper than that folder"


def drop_all(texts, agent):
    """Deletes the folders named with --drop, each checked again now; a link found by then is left alone."""
    for text in texts:
        path, why = drop_check(text, agent)
        if path is None:
            print(f"window: not dropped: {why}", file=sys.stderr, flush=True)
            continue
        if not os.path.lexists(path):
            continue
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()
        print(f"window: dropped {path}", file=sys.stderr, flush=True)


def sizes_report():
    """What `list` shows beside the jobs: the build folder of each agent, and the temporary folders over 1 GiB."""
    for name, kib in cached("build", measure_builds, ttl=REPORT_TTL).items():
        print(f"  build/{name}: {kib / 1024:.0f} MiB")
    for name, kib in cached("temp", measure_temps, ttl=REPORT_TTL).items():
        print(f"  temporary {name}: {kib / 1024:.0f} MiB")


def run(args):
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        sys.exit("no command after --")
    agent = agent_of(args.name)
    for text in args.drop:
        path, why = drop_check(text, agent)
        if path is None:
            sys.exit(f"window: not run: {why}")
    if agent is not None:
        used = build_mib(agent)
        if used > BUILD_LIMIT_MIB:
            # nobody is refused by a figure from before the clearing
            used = build_mib(agent, anew=True)
        if used > BUILD_LIMIT_MIB:
            sys.exit(f"window: build/{agent} takes {used} MiB, more than {BUILD_LIMIT_MIB} MiB: убери законченное "
                     f"(delete the folders of finished runs in build/{agent}, then start again)")
    jobs = min(args.jobs, CORES)
    if (args.mib or 0) > MOST_MIB:
        sys.exit(f"window: --mib {args.mib} is more than one run can have here ({MOST_MIB} MiB); give the peak the run really has, the log says it")
    record = {"name": args.name, "jobs": jobs, "minutes": args.minutes, "mib": args.mib or jobs * JOB_MIB,
              "pid": os.getpid(), "state": "waiting", "asked": time.time()}
    with Desk():
        own = PLACE / f"{time.time_ns():020d}-{os.getpid()}.ticket"
        ticket = open(own, "w", encoding="utf-8")
        fcntl.flock(ticket, fcntl.LOCK_EX)
        ticket.write(json.dumps(record, ensure_ascii=False))
        ticket.flush()
    child = None

    def stop(number, _frame):
        if child is not None and child.poll() is None:
            os.killpg(child.pid, number)
        else:
            own.unlink(missing_ok=True)
            sys.exit(128 + number)
    for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        signal.signal(number, stop)
    said = None
    while True:
        with Desk():
            reason = why_not(own, record, tickets(own))
            if reason is None:
                record.update(state="running", started=time.time())
                write(own, record)
                break
        if reason != said:
            print(f"window: waits, {reason}", file=sys.stderr, flush=True)
            said = reason
        time.sleep(PAUSE)
    print(f"window: starts after {record['started'] - record['asked']:.0f} s", file=sys.stderr, flush=True)
    peak = 0
    try:
        # the command holds the lock of the ticket too: a window whose keeper is killed is given back when its command ends
        child = subprocess.Popen(command, start_new_session=True, pass_fds=(ticket.fileno(),))
        while True:
            try:
                code = child.wait(timeout=PAUSE)
                break
            except subprocess.TimeoutExpired:
                peak = max(peak, tree_mib(child.pid))
    except OSError as error:
        print(f"window: not started: {error}", file=sys.stderr)
        code = 127
    with Desk():
        with open(PLACE / "log.tsv", "a", encoding="utf-8") as log:
            log.write(f"{time.strftime('%d.%m %H:%M')}\t{args.name}\tjobs {jobs}\twaited {record['started'] - record['asked']:.0f} s"
                      f"\ttook {time.time() - record['started']:.0f} s\tpeak {peak} MiB\texit {code}\n")
        own.unlink(missing_ok=True)
    drop_all(args.drop, agent)
    print(f"window: over, exit {code}, peak {peak} MiB", file=sys.stderr, flush=True)
    sys.exit(code if code >= 0 else 128 - code)


def show(_args):
    with Desk():
        found = tickets()
    print(f"{sum(r['jobs'] for _, r in found if r['state'] == 'running')} of {CORES} jobs are taken, {free_mib()} MiB are free, {disk_mib()} MiB on the disk")
    for _, r in found:
        since = time.time() - r.get("started", r["asked"])
        print(f"  {r['state']} {since / 60:.0f} min of about {r['minutes']}: {r['name']} (jobs {r['jobs']}, {r['mib']} MiB)")
    sys.stdout.flush()
    sizes_report()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parts = parser.add_subparsers(required=True)
    one = parts.add_parser("run")
    one.add_argument("--jobs", type=int, required=True)
    one.add_argument("--minutes", type=float, required=True)
    one.add_argument("--mib", type=int)
    one.add_argument("--drop", action="append", default=[], metavar="FOLDER",
                     help="delete this folder when the command ends (repeatable): only inside build/<agent>/ or a scratchpad, never a link")
    one.add_argument("name")
    one.add_argument("command", nargs=argparse.REMAINDER)
    one.set_defaults(act=run)
    parts.add_parser("list").set_defaults(act=show)
    args = parser.parse_args()
    args.act(args)


if __name__ == "__main__":
    main()
