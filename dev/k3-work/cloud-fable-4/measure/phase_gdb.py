# The boundaries of the steps of one translation, by gdb (a measurement only; the tool is not changed).
#   CF4_PHASES=phases.txt CF4_LOG=out.tsv gdb -q -batch -x phase_gdb.py --args TOOL recipe.lm2 FOLDER program.lm2 OUT
# One line for each entry and each return of a function of the list:
#   enter|leave, the function, wall seconds, CPU nanoseconds of the tool (/proc/PID/schedstat), VmRSS KiB, VmHWM KiB.
# The CPU time is the tool's own: what gdb spends at a stop is not in it.
import gdb, os, time
names = [l.strip() for l in open(os.environ['CF4_PHASES']) if l.strip()]
log = open(os.environ['CF4_LOG'], 'w')
t0 = None
def stamp(what, name):
    global t0
    pid = gdb.selected_inferior().pid
    now = time.monotonic()
    if t0 is None: t0 = now
    cpu = int(open('/proc/%d/schedstat' % pid).read().split()[0])
    rss = hwm = 0
    for l in open('/proc/%d/status' % pid):
        if l.startswith('VmRSS:'): rss = int(l.split()[1])
        elif l.startswith('VmHWM:'): hwm = int(l.split()[1])
    log.write('%s\t%s\t%.6f\t%d\t%d\t%d\n' % (what, name, now - t0, cpu, rss, hwm)); log.flush()
class Leave(gdb.FinishBreakpoint):
    def __init__(self, name):
        super().__init__(gdb.newest_frame(), internal=True); self.name = name
    def stop(self):
        stamp('leave', self.name); return False
    def out_of_scope(self):
        stamp('lost', self.name)
class Enter(gdb.Breakpoint):
    def __init__(self, name):
        super().__init__(name, internal=True); self.name = name
    def stop(self):
        stamp('enter', self.name)
        if self.name != 'main': Leave(self.name)
        return False
gdb.execute('set pagination off'); gdb.execute('set confirm off')
Enter('main')
for n in names: Enter(n)
gdb.execute('run')
log.close()
