# A sampling profiler for a product: starts it, stops its main thread every 4 ms by ptrace, notes where it stands, and names the places.
# Linux x86-64; no change of the program, no perf. Use: python3 -I sample.py BINARY [HOW_MANY_LINES]
import bisect, collections, ctypes, os, re, subprocess, sys, time

SEIZE, INTERRUPT, CONT, GETREGS = 0x4206, 0x4207, 7, 12
libc = ctypes.CDLL(None, use_errno=True)
libc.ptrace.argtypes = [ctypes.c_long, ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p]
libc.ptrace.restype = ctypes.c_long

binary = sys.argv[1]
child = subprocess.Popen([binary], stdout=subprocess.DEVNULL)
assert libc.ptrace(SEIZE, child.pid, None, None) == 0, ctypes.get_errno()
registers = (ctypes.c_ulonglong * 27)()
samples = []
while True:
    time.sleep(0.004)
    if libc.ptrace(INTERRUPT, child.pid, None, None) != 0:
        break
    _, status = os.waitpid(child.pid, 0)
    if not os.WIFSTOPPED(status):
        break
    # an interrupt stops with the event in the high bytes; a signal of the program's own is passed on
    signal_of_program = 0 if status >> 16 else os.WSTOPSIG(status)
    if status >> 16 and libc.ptrace(GETREGS, child.pid, None, registers) == 0:
        samples.append(registers[16])  # rip
    libc.ptrace(CONT, child.pid, None, ctypes.c_void_p(signal_of_program))

table = []
for line in subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines():
    parts = line.split()
    if len(parts) == 3 and parts[1] in "tTwW":
        table.append((int(parts[0], 16), re.sub(r"_[0-9a-f]{16}$", "", parts[2])))
starts = [address for address, _ in table]


def tell(title, some):
    counted = collections.Counter()
    for address in some:
        at = bisect.bisect_right(starts, address) - 1
        counted[table[at][1] if at >= 0 and address < starts[-1] + 65536 else "(a library or the kernel)"] += 1
    print(title, "samples", len(some))
    for name, count in counted.most_common(int(sys.argv[2]) if len(sys.argv) > 2 else 24):
        print(f"{100 * count / max(1, len(some)):5.1f}% {count:6d} {name}")


# SAMPLE_PARTS: the second quarter of the run and the last quarter apart, for what grows with the run
if os.environ.get("SAMPLE_PARTS"):
    quarter = len(samples) // 4
    tell("second quarter:", samples[quarter:2 * quarter])
    tell("last quarter:", samples[3 * quarter:])
else:
    tell("all:", samples)
