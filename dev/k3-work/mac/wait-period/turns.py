"""turns.py BUILT_FOLDER NAME...: for a probe root*/lane*, the turns a second between its lines "start" and "done" (the process is
ended after "done"); for `awaiting`, the wall and processor seconds of the whole process."""
import os
import signal
import subprocess
import sys
import time

built = sys.argv[1]
for name in sys.argv[2:]:
    folder = built + '/' + name
    if not os.path.exists(folder + '/lmx'):
        print(name, ': not built')
        continue
    begun = time.monotonic()
    program = subprocess.Popen(['./lmx'], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    signal.signal(signal.SIGALRM, lambda *_: program.kill())
    signal.alarm(90)
    if name == 'awaiting':
        program.stdout.read()
        _, status, used = os.wait4(program.pid, 0)
        print('%s: %.2f s, processor %.2f s, exit %d' % (name, time.monotonic() - begun, used.ru_utime + used.ru_stime, os.waitstatus_to_exitcode(status)))
    else:
        turns = int(''.join(c for c in name if c.isdigit()))
        first = program.stdout.readline()
        start = time.monotonic()
        last = program.stdout.readline()
        spent = time.monotonic() - start
        program.kill()
        program.wait()
        if first == b'start\n' and last == b'done\n':
            print('%s: %d turns in %.3f s, %.0f a second' % (name, turns, spent, (turns - 1) / spent))
        else:
            print('%s: no "start"/"done" (%r %r)' % (name, first, last))
    signal.alarm(0)
