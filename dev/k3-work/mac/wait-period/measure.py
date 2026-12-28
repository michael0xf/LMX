"""The judges of the wait period on macOS (mac, 28 December): measure.py BUILT_FOLDER...   each folder holds idle1/, idle10/,
pingpong/, onechild/ with the product `lmx` of the probes (tests/). Prints wake-ups a second of the idle programs (context
switches, by top), the wall time of 200 letters there and back, and the time from the last statement to the end of the process."""
import re
import statistics
import subprocess
import sys
import time


def switches(folder):
    program = subprocess.Popen(['./lmx'], cwd=folder, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)
    shown = subprocess.run(['top', '-l', '2', '-s', '8', '-pid', str(program.pid), '-stats', 'pid,csw,threads'],
                           capture_output=True, text=True).stdout
    rows = [line.split() for line in shown.splitlines() if line.startswith(str(program.pid) + ' ')]
    code = program.wait()
    if len(rows) < 2:
        return 'no sample (exit %d)' % code
    first, last = (int(re.sub(r'\D', '', row[1])) for row in (rows[0], rows[-1]))
    return '%.0f context switches a second, %s threads, exit %d' % ((last - first) / 8, rows[-1][2], code)


def wall(folder, times):
    spent, codes = [], set()
    for _ in range(times):
        start = time.monotonic()
        codes.add(subprocess.run(['./lmx'], cwd=folder, capture_output=True).returncode)
        spent.append(time.monotonic() - start)
    return 'median %.3f s, most %.3f s, exit %s' % (statistics.median(spent), max(spent), sorted(codes))


def ending(folder, times):
    spent, codes = [], set()
    for _ in range(times):
        program = subprocess.Popen(['./lmx'], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        program.stdout.readline()
        start = time.monotonic()
        codes.add(program.wait())
        spent.append(time.monotonic() - start)
    return 'median %.1f ms, most %.1f ms, exit %s' % (statistics.median(spent) * 1000, max(spent) * 1000, sorted(codes))


for built in sys.argv[1:]:
    print('==', built)
    print('idle, 1 made Thread :', switches(built + '/idle1'))
    print('idle, 10 made Threads:', switches(built + '/idle10'))
    print('200 letters there and back:', wall(built + '/pingpong', 5))
    print('last statement to the end :', ending(built + '/onechild', 15))
