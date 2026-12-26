"""Give one translator at a time a bounded turn on the shared Linux host."""
from contextlib import contextmanager
import fcntl
import os
from pathlib import Path
import shutil
import time


class Busy(RuntimeError):
    """The caller should save its position and return to the scheduler."""


def counter(file, key):
    with open('/proc/' + file) as src:
        return next(int(line.split()[1]) for line in src if line.startswith(key+' '))


def available():
    return counter('meminfo', 'MemAvailable:') // 1024


def kills():
    return counter('vmstat', 'oom_kill')


def reason(out=None):
    mem = available()
    load = os.getloadavg()[0]
    if mem < int(os.getenv('WATCH_FREE_MIB', '1500')) or load >= 14:
        return f'available {mem} MiB, load {load:.2f}'
    if out and shutil.disk_usage(out).free < int(os.getenv('WATCH_DISK_MIB','512')) * 2**20:
        return 'insufficient output space'
    return None


@contextmanager
def slot(out=None, wait=8):
    # Check again after locking. Release before sleeping, even under contention.
    deadline = time.monotonic() + wait
    with (Path.home()/'.astra1-watch.lock').open('a') as lock:
        while True:
            why = reason(out)
            if why is None:
                try:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    why = 'another Astra-1 command is active'
                else:
                    try:
                        why = reason(out)
                        if why is None:
                            yield
                            return
                    finally:
                        fcntl.flock(lock, fcntl.LOCK_UN)
            left = deadline - time.monotonic()
            if left <= 0:
                raise Busy(why)
            time.sleep(min(1, left))
