"""One bounded Linux night. The calling scheduler supplies a new output folder."""
import argparse
import fcntl
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

import cases
from continue_layouts import read, save
from inspect_layouts import summarize
from instrument import choose, THREADS

HERE = Path(__file__).resolve().parent
DAILY = {'layouts': ['typed_head_letters'], 'address': ['@self', 'physical'],
         'memory': ['@self'], 'thread': THREADS}
# 27 December (Opus): interpreter_check is left out of the memory section: the frames under MemorySanitizer do not fit the 8 MiB stack
# that the kernel gives every Thread at depth 1000 (lmx-dev/kernel-3/kernel/platform.lm2:37); see dev/k3-work/haiku/night225/README.md
LEFT_OUT = {'memory': {'interpreter_check'}}
# Use cumulative deadlines, so a short stage gives the next stage more time.
# 27 December (Opus): the memory section first, then the threads, then the layouts and the address. The minutes are cumulative deadlines.
MINUTES = {'memory': 25, 'thread': 42, 'layouts': 50, 'address': 59}


def rotate(rows, fixed, first):
    ring = [r.name for r in rows if r.name not in fixed]
    i = ring.index(first) if first in ring else 0
    return ring[i:] + ring[:i]


def invoke(cmd, deadline, log, fixed):
    left = deadline - time.monotonic()
    if left < 2:
        return 'TIME' if fixed else 'END'
    # haiku (26 Dec 2026): each check takes its place through the WSL room (room_wsl_q.sh), so that the day's runs are not starved;
    # the room passes the command's exit code through, so 75 (BUSY) and 0/1 keep their meaning
    room = os.environ.get('NIGHT_ROOM', '/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh')
    env = dict(os.environ, ROOM_WHO='night-224')
    # LD_PRELOAD is set by the layouts section itself (layouts.py: seeds 57 and 89 with libjemalloc.so.2, seed 145 with libtbbmalloc_proxy.so.2); it is not removed here
    proc = subprocess.Popen(['bash', room, *cmd], stdout=log, stderr=subprocess.STDOUT, start_new_session=True, env=env)
    try:
        code = proc.wait(timeout=left)
    except subprocess.TimeoutExpired:
        # Terminate only this child's process group, including the C compiler.
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait()
        return 'TIME' if fixed else 'END'
    if code == 75:
        return 'BUSY'
    return 'DONE' if code in (0,1) else 'ERROR'


def check(a, mode, name, deadline, log, fixed):
    args = ['--root', a.root, '--tool', a.tool]
    def call(file, *rest):
        return invoke([sys.executable, '-B', HERE/file, *args, *rest], deadline, log, fixed)
    dest = a.out/mode
    if mode == 'layouts':
        primary, extra = dest/name/'five', dest/name/'six'
        result = call('continue_layouts.py','--out',primary,name)
        if result != 'DONE':
            return result
        if not (primary/'cases'/(name+'.json')).exists():
            return 'ERROR'
        result = call('spacing.py','--out',extra,'--reference',primary,'--gaps',a.gaps,name)
        if result != 'DONE':
            return result
        if not (extra/'cases'/(name+'.json')).exists():
            return 'ERROR'
        facts = summarize(primary, extra)
        return 'PASS' if facts['primary']==facts['spacing']=={'PASS': 1} else 'DIFF'
    result = call('instrument.py','--out',dest,'--mode',mode,
                  '--self-only' if name=='@self' else name)
    if result != 'DONE':
        return result
    path = dest/'cases'/(name+'.json')
    return read(path)['status'] if path.exists() else 'ERROR'


def main():
    start = time.monotonic()
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ('root','tool','out','gaps','cursor'):
        p.add_argument('--'+arg, type=lambda s:Path(s).resolve(), required=True)
    p.add_argument('--minutes', type=int, default=60, choices=range(1,61), metavar='1..60')
    p.add_argument('--plan', action='store_true', help='list nightly tasks without launching them')
    a = p.parse_args()
    table = cases.load(a.root)
    if not a.plan:
        if not a.tool.is_file() or not a.gaps.is_file():
            p.error('missing tool or gaps.so')
        a.cursor.parent.mkdir(parents=True,exist_ok=True)
        lock=Path(str(a.cursor)+'.lock').open('a')
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 75
        a.out.mkdir(parents=True,exist_ok=False)
    position = read(a.cursor) if a.cursor.exists() else {}
    records = []
    failed = False
    for mode, minute in MINUTES.items():
        rows = [r for r in choose(mode, table, a.root) if r.name not in LEFT_OUT.get(mode, ())]
        fixed = DAILY[mode]
        if set(fixed) - {r.name for r in rows} - {'@self'}:
            p.error('missing nightly case in '+mode)
        ring = rotate(rows, fixed, position.get(mode))
        deadline = start + minute*a.minutes
        if a.plan:
            print(mode, 'daily', *fixed, '| rotating',len(ring),'next',ring[:1])
            continue
        with (a.out/(mode+'.log')).open('a') as log:
            for name in fixed + ring:
                is_fixed = name in fixed
                if (a.out/'PAUSE').exists():
                    return 75
                status = check(a, mode, name, deadline, log, is_fixed)
                elapsed = round(time.monotonic()-start, 2)
                records.append(dict(mode=mode, case=name, daily=is_fixed, status=status, elapsed=elapsed))
                save(a.out/'night.json',records)
                print(elapsed,mode,name,status,flush=True)
                if status not in ('PASS','END'):
                    failed = True
                if status == 'BUSY':
                    return 75
                if status in ('ERROR','TIME','END'):
                    break
                if not is_fixed:
                    position[mode] = ring[(ring.index(name)+1)%len(ring)]
                    save(a.cursor,position)
    return int(failed)


if __name__=='__main__':
    sys.exit(main())
